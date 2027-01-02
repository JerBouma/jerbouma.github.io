# Articles with a date in the future (front matter `date: 2026-11-29 09:00:00 +0100`) are left
# out of the build until that moment, so they don't appear on /insights, in the sitemap, feed or
# search before then. An article goes out on its day: every build from midnight Amsterdam time
# includes it, whatever the time in its date, so the Pages workflow's Tuesday runs have it online
# in the morning, long before 15:00.
# A link to an article that isn't online yet is shown as plain text, and becomes a link in the
# first build after that article's day. A sentence that only points to it ("There is more on that
# in ...") is left out until then.
# Set SHOW_SCHEDULED=1 to build them anyway (previewing a scheduled article locally).
# The pages left out are kept in ScheduledArticles.pages, for the upcoming Medium versions on
# the unlisted /m7r4 page (_plugins/medium_versions.rb).
module ScheduledArticles
  class << self
    attr_accessor :pages
  end
  self.pages = []

  class Generator < Jekyll::Generator
    safe true
    priority :highest

    def generate(site)
      ScheduledArticles.pages = []
      return if ENV["SHOW_SCHEDULED"] == "1"

      today = Time.now.to_date # the site's time zone
      scheduled = site.pages.select do |page|
        page.data["collection"] == "article" && page.data["date"] && to_time(page.data["date"]).to_date > today
      end
      scheduled.each do |page|
        Jekyll.logger.info "Scheduled:", "#{page.url} (#{page.data['date']})"
        site.pages.delete(page)
      end
      ScheduledArticles.pages = scheduled
      unlink(site.pages, scheduled, today)
    end

    private

    MARKDOWN = %r~(?<!!)\[([^\[\]]+)\]\((?:https://www\.jeroenbouma\.com)?(/articles/[\w-]+)(?:#[\w-]*)?\)(?:\{:[^}]*\})?~
    HTML = %r~<a\b[^>]*href="(?:https://www\.jeroenbouma\.com)?(/articles/[\w-]+)(?:#[\w-]*)?"[^>]*>(.*?)</a>~m

    # A sentence, and the words that make it a pointer to another article.
    SENTENCE = %r~(?:(?<=[.!?] )|(?<=\A)|(?<=\n))[^\n.!?|]*?\]\((?:https://www\.jeroenbouma\.com)?(/articles/[\w-]+)[^)]*\)[^\n.!?|]*[.!?](?: |(?=\n|\z))~
    POINTER = /I wrote about|There is more on|My earlier piece on|, see \[/

    # A scheduled article is measured on its own day: that is when its Medium version is used.
    def unlink(live, scheduled, today)
      days = scheduled.to_h { |page| [page.data["permalink"].to_s.chomp("/"), to_time(page.data["date"]).to_date] }
      return if days.empty?

      (live + scheduled).each do |page|
        next unless page.content.to_s.include?("/articles/")

        from = scheduled.include?(page) ? to_time(page.data["date"]).to_date : today
        page.content = page.content
          .gsub(SENTENCE) { (day = days[$1]) && day > from && $&.match?(POINTER) ? "" : $& }
          .gsub(MARKDOWN) { (day = days[$2]) && day > from ? $1 : $& }
          .gsub(HTML) { (day = days[$1]) && day > from ? $2 : $& }
      end
    end

    # A plain date (2026-11-29) counts as midnight in the site's time zone.
    def to_time(value)
      value.is_a?(Date) && !value.is_a?(DateTime) ? Time.new(value.year, value.month, value.day) : Time.parse(value.to_s)
    end
  end
end

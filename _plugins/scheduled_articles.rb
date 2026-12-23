# Articles with a date in the future (front matter `date: 2026-11-29 09:00:00 +0100`) are left
# out of the build until that moment, so they don't appear on /insights, in the sitemap, feed or
# search before then. An article goes out on its day: every build from midnight Amsterdam time
# includes it, whatever the time in its date, so the Pages workflow's Tuesday runs have it online
# in the morning, long before 15:00.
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
    end

    private

    # A plain date (2026-11-29) counts as midnight in the site's time zone.
    def to_time(value)
      value.is_a?(Date) && !value.is_a?(DateTime) ? Time.new(value.year, value.month, value.day) : Time.parse(value.to_s)
    end
  end
end

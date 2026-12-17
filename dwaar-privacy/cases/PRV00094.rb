class ApplicationController < ActionController::Base
  before_action :tag_error_reports

  private

  def tag_error_reports
    return unless current_user
    Sentry.set_user(id: current_user.id, email: current_user.email)
  end
end

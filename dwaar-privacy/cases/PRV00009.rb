class PasswordResetsController < ApplicationController
  def create
    user = User.find_by!(email: params.require(:email))
    token = user.generate_reset_token!
    Rails.logger.info "Password reset requested for #{user.email}"
    PasswordMailer.with(user: user, token: token).reset.deliver_later
    head :accepted
  end
end

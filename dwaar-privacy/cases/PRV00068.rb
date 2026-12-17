module Auth
  class TokenIssuer
    SECRET = Rails.application.credentials.jwt_secret

    def self.issue(user)
      payload = { sub: user.id, role: user.role, exp: 1.hour.from_now.to_i }
      JWT.encode(payload, SECRET, "HS256")
    end
  end
end

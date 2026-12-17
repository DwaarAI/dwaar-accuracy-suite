class Profile
  attr_reader :nickname

  def rename(nickname)
    @nickname = nickname
  end
end

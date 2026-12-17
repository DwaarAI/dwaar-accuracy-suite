export function rememberProfile(user) {
  const profile = { email: user.email, phone: user.phoneNumber };
  localStorage.setItem("profile", JSON.stringify(profile));
}

export function loadProfile() {
  return JSON.parse(localStorage.getItem("profile") || "{}");
}

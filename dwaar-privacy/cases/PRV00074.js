export function rememberProfile(user) {
  const profile = { id: user.id, theme: user.theme };
  localStorage.setItem("profile", JSON.stringify(profile));
}

export function loadProfile() {
  return JSON.parse(localStorage.getItem("profile") || "{}");
}

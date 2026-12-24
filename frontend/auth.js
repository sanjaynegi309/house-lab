window.addEventListener("load", async () => {
  const box = document.querySelector("#login");
  try {
    await Clerk.load({ ui: { ClerkUI: window.__internal_ClerkUICtor } });
    if (Clerk.user) {
      Clerk.mountUserButton(document.querySelector("#account"));
      document.querySelector("#estimate").hidden = false;
    } else {
      Clerk.mountSignIn(box);
    }
  } catch (error) {
    console.error("Clerk initialization failed:", error);
    box.textContent = "Sign-in unavailable. Check Clerk configuration.";
  }
});

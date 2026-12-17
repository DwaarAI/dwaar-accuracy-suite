using Microsoft.AspNetCore.Mvc;

namespace Example.Web;

public class PreferencesController : Controller
{
    public IActionResult Remember(User user)
    {
        Response.Cookies.Append("email", user.Email);
        return RedirectToAction("Index");
    }
}

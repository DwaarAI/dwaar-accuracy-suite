using Microsoft.AspNetCore.Mvc;

namespace Example.Web;

public class PreferencesController : Controller
{
    public IActionResult Remember(User user)
    {
        Response.Cookies.Append("uid", user.Id.ToString());
        return RedirectToAction("Index");
    }
}

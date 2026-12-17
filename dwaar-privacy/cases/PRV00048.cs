using Microsoft.Extensions.Logging;

namespace Example.Accounts;

public class PasswordService
{
    private readonly ILogger<PasswordService> _logger;

    public PasswordService(ILogger<PasswordService> logger)
    {
        _logger = logger;
    }

    public void Changed(User user)
    {
        _logger.LogInformation("Password changed for {User}", user.Email);
    }
}

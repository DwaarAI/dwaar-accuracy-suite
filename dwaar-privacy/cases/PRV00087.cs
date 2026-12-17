using System.IO;

namespace Example.Reports;

public class VisitExport
{
    public void Append(string path, Patient patient, int visitCount)
    {
        File.AppendAllText(path, $"{patient.Email},{patient.DateOfBirth}\n");
    }
}

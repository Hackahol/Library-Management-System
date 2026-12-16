CREATE PROCEDURE dbo.UpdateFine2
AS
BEGIN
    SET NOCOUNT ON;

    INSERT INTO dbo.Fines
    (
        LoanID,
        MemberID,
        DaysLate,
        FineAmount
    )
    SELECT
        L.LoanID,
        L.MemberID,
        DATEDIFF(DAY, L.DueDate, L.ReturnDate) AS DaysLate,
        DATEDIFF(DAY, L.DueDate, L.ReturnDate) * S.FinePerDay
    FROM dbo.Loans L
    CROSS JOIN dbo.LibrarySettings S
    WHERE L.ReturnDate > L.DueDate
      AND NOT EXISTS
      (
          SELECT 1
          FROM dbo.Fines F
          WHERE F.LoanID = L.LoanID
      );
END;
GO
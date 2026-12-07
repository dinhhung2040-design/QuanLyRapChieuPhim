namespace QLRCP.DAL
{
    public class BaoCaoDAL
    {
        public string LayCauTruyVanDoanhThuTheoThang()
        {
            return @"SELECT ISNULL(SUM(TongTien), 0)
                     FROM HoaDon
                     WHERE MONTH(NgayLap) = @Thang AND YEAR(NgayLap) = @Nam;";
        }

        public string LayCauTruyVanDoanhThuTheoNgay()
        {
            return @"SELECT ISNULL(SUM(TongTien), 0)
                     FROM HoaDon
                     WHERE CAST(NgayLap AS DATE) = @Ngay;";
        }
    }
}

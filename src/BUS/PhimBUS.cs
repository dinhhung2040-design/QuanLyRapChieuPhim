namespace QLRCP.BUS
{
    public class PhimBUS
    {
        public bool KiemTraThongTinPhim(string tenPhim, int thoiLuong)
        {
            if (string.IsNullOrWhiteSpace(tenPhim) || thoiLuong <= 0)
            {
                return false;
            }
            return true;
        }
    }
}

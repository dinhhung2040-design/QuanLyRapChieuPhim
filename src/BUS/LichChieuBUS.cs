using System;

namespace QLRCP.BUS
{
    public class LichChieuBUS
    {
        public bool KiemTraTrungLich(
            int maPhongMoi,
            DateTime batDauMoi,
            int thoiLuongMoi,
            int maPhongHienTai,
            DateTime batDauHienTai,
            int thoiLuongHienTai)
        {
            if (maPhongMoi != maPhongHienTai)
            {
                return false;
            }

            DateTime ketThucMoi = batDauMoi.AddMinutes(thoiLuongMoi);
            DateTime ketThucHienTai = batDauHienTai.AddMinutes(thoiLuongHienTai);

            return batDauMoi < ketThucHienTai && ketThucMoi > batDauHienTai;
        }
    }
}

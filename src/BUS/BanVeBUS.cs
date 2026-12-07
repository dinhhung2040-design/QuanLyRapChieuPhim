using System.Collections.Generic;

namespace QLRCP.BUS
{
    public class BanVeBUS
    {
        public string LayTrangThaiGhe(string maGhe, HashSet<string> danhSachGheDaDat, HashSet<string> danhSachGheDangChon)
        {
            if (danhSachGheDaDat.Contains(maGhe))
            {
                return "DaDat";
            }
            if (danhSachGheDangChon.Contains(maGhe))
            {
                return "DangChon";
            }
            return "Trong";
        }

        public decimal TinhTongTienHoaDon(ICollection<string> danhSachGheChon, decimal giaVeMoiGhe)
        {
            if (danhSachGheChon == null || danhSachGheChon.Count == 0 || giaVeMoiGhe <= 0)
            {
                return 0m;
            }
            return danhSachGheChon.Count * giaVeMoiGhe;
        }
    }
}

import pyodbc

CONN_STR = (
    "DRIVER={ODBC Driver 17 for SQL Server};"
    "SERVER=DESKTOP-OQCFR3J;"
    "DATABASE=StudyTracker;"
    "Trusted_Connection=yes;"
)

def get_connection():
    return pyodbc.connect(CONN_STR)

def lay_danh_sach_mon():
    connection = get_connection()
    with connection :
        cursor = connection.cursor()
        cursor.execute('''
                        SELECT MaMon, TenMon, SoTinChi, MucTieuGioHoc 
                        FROM dbo.MonHoc
                        ''')
        return cursor.fetchall()

def lay_danh_sach_cong_viec():
    connection = get_connection()
    with connection:
        cursor = connection.cursor()
        cursor.execute('''
                        SELECT cv.MaCV, mh.TenMon, cv.TenCongViec, cv.HanChot, cv.SoGioDaHoc, cv.TrangThai
                        FROM dbo.MonHoc as mh
                        INNER JOIN dbo.CongViec as cv
                        on cv.MaMon = mh.MaMon
                        ''')
        return cursor.fetchall()

def them_mon_hoc(ten_mon, so_tin_chi, muc_tieu_gio):
    connection = get_connection()
    sql = "INSERT INTO dbo.MonHoc (MaMon, TenCongViec, HanChot) VALUES (?, ?, ?)"
    with connection :
        cursor = connection.cursor()
        cursor.execute(sql, (ten_mon, so_tin_chi, muc_tieu_gio))
        connection.commit()

def them_cong_viec(ma_mon, ten_cv, han_chot):
    connection = get_connection()
    sql = "INSERT INTO dbo.CongViec (MaMon, TenCongViec, HanChot) VALUES (?, ?, ?)"
    with connection:
        cursor = connection.cursor()
        cursor.execute(sql, (ma_mon, ten_cv, han_chot))
        connection.commit()

def cap_nhat_trang_thai(ma_cv, trang_thai):
    sql = "UPDATE dbo.CongViec SET TrangThai = ? WHERE MaCV = ?"
    with get_connection() as connection:
        cursor = connection.cursor()
        cursor.execute(sql, (trang_thai, ma_cv))
        connection.commit()

def xoa_cong_viec(ma_cv):
    sql = "DELETE FROM dbo.CongViec WHERE MaCV = ?"
    with get_connection() as connection:
        cursor = connection.cursor()
        cursor.execute(sql, (ma_cv,))  # Bắt buộc có dấu phẩy để Python hiểu đây là tuple 1 phần tử
        connection.commit()

def thong_ke_cong_viec():
    sql = """
        SELECT
            COUNT(*) AS TongCV,
            ISNULL(SUM(CASE WHEN TrangThai = N'Hoàn thành' THEN 1 ELSE 0 END), 0) AS HoanThanh,
            ISNULL(SUM(CASE WHEN TrangThai = N'Đang làm' THEN 1 ELSE 0 END), 0) AS DangLam,
            ISNULL(SUM(CASE WHEN TrangThai = N'Chưa làm' THEN 1 ELSE 0 END), 0) AS ChuaLam,
            ISNULL(SUM(SoGioDaHoc), 0) AS TongGioHoc
        FROM dbo.CongViec
    """
    with get_connection() as connection:
        cursor = connection.cursor()
        cursor.execute(sql)
        return cursor.fetchone()

def cong_gio_hoc(ma_cv, so_gio_them):
    sql = "UPDATE dbo.CongViec SET SoGioDaHoc = SoGioDaHoc + ? WHERE MaCV = ?"
    with get_connection() as connection:
        cursor = connection.cursor()
        cursor.execute(sql, (so_gio_them, ma_cv))
        connection.commit()
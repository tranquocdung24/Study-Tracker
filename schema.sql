CREATE DATABASE StudyTracker;
GO
USE StudyTracker;
GO

CREATE TABLE MonHoc (
    MaMon INT IDENTITY(1,1) PRIMARY KEY,
    TenMon NVARCHAR(100) NOT NULL UNIQUE,
    SoTinChi INT NOT NULL CHECK (SoTinChi > 0),
    MucTieuGioHoc FLOAT NOT NULL DEFAULT 30 CHECK (MucTieuGioHoc > 0)
);

CREATE TABLE CongViec (
    MaCV INT IDENTITY(1,1) PRIMARY KEY,
    MaMon INT NOT NULL FOREIGN KEY REFERENCES MonHoc(MaMon),
    TenCongViec NVARCHAR(200) NOT NULL,
    HanChot DATE NOT NULL,
    SoGioDaHoc FLOAT NOT NULL DEFAULT 0 CHECK (SoGioDaHoc >= 0),
    TrangThai NVARCHAR(30) NOT NULL DEFAULT N'Chưa làm'
        CHECK (TrangThai IN (N'Chưa làm', N'Đang làm', N'Hoàn thành'))
);

INSERT INTO dbo.MonHoc (TenMon, SoTinChi, MucTieuGioHoc)
VALUES
    (N'Thiết kế web', 3, 45),
    (N'Toán rời rạc', 3, 40),
    (N'Cấu trúc dữ liệu & Giải thuật', 3, 60),
    (N'Lập trình hướng đối tượng', 3, 30),
    (N'Tư tưởng Hồ Chí Minh', 2, 20),
    (N'Kiến trúc và Tổ chức máy tính', 3, 35);

INSERT INTO dbo.CongViec (MaMon, TenCongViec, HanChot, SoGioDaHoc, TrangThai)
VALUES
    (1, N'Hoàn thành trang đăng nhập và đăng ký bằng HTML, CSS, JavaScript',
        '2026-12-27', 3.5, N'Đang làm'),
    (1, N'Thiết kế giao diện trang quản lý sinh viên bằng CSS Grid và Flexbox',
        '2026-12-28', 2.0, N'Đang làm'),
    (2, N'Giải 15 bài tập về mệnh đề logic và bảng chân trị',
        '2026-12-28', 2.5, N'Chưa làm'),
    (2, N'Giải 10 bài tập về tập hợp, quan hệ và ánh xạ',
        '2026-12-29', 0, N'Chưa làm'),
    (3, N'Cài đặt Stack và Queue bằng danh sách liên kết trong C++',
        '2026-12-29', 3.0, N'Đang làm'),
    (3, N'Giải 10 bài tập về Binary Search và Two Pointers',
        '2026-12-30', 2.0, N'Chưa làm'),
    (3, N'Cài đặt thuật toán Merge Sort và Quick Sort bằng C++',
        '2026-12-31', 0, N'Chưa làm'),
    (4, N'Xây dựng lớp SinhVien với constructor, destructor và các phương thức',
        '2027-01-01', 2.0, N'Đang làm'),
    (4, N'Thực hành tính kế thừa và đa hình trong C++',
        '2027-01-02', 0, N'Chưa làm'),
    (5, N'Tóm tắt nội dung chương 1 về cơ sở hình thành tư tưởng Hồ Chí Minh',
        '2027-01-02', 1.5, N'Chưa làm'),
    (5, N'Hoàn thành 30 câu hỏi trắc nghiệm môn Tư tưởng Hồ Chí Minh',
        '2027-01-03', 0, N'Chưa làm'),
    (6, N'Vẽ sơ đồ cấu trúc cơ bản của hệ thống máy tính và giải thích chức năng từng bộ phận',
        '2027-01-03', 1.0, N'Chưa làm'),
    (6, N'Chuyển đổi 20 số giữa hệ nhị phân, thập phân và thập lục phân',
        '2027-01-04', 0, N'Chưa làm');
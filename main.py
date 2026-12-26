import sys
import os
import db
import PyQt5

os.environ["QT_QPA_PLATFORM_PLUGIN_PATH"] = os.path.join(
    os.path.dirname(PyQt5.__file__), "Qt5", "plugins", "platforms"
)

from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QLabel, QLineEdit, QComboBox, QDateEdit, QPushButton,
    QTableWidget, QTableWidgetItem, QMessageBox, QHeaderView,
    QDoubleSpinBox
)
from PyQt5.QtCore import QDate, Qt
from PyQt5.QtGui import QColor, QFont


class StudyTrackerApp(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Study Tracker - Python & SQL Server")
        self.resize(950, 580)
        self.init_ui()
        self.load_mon_hoc()
        self.load_cong_viec()

    def init_ui(self):
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        main_layout = QVBoxLayout(central_widget)

        # --- Khu vực 1: Form thêm công việc ---
        form_layout = QHBoxLayout()

        self.cbo_mon = QComboBox()
        self.txt_ten_cv = QLineEdit()
        self.txt_ten_cv.setPlaceholderText("Nhập tên bài tập / deadline...")

        self.date_han_chot = QDateEdit()
        self.date_han_chot.setCalendarPopup(True)
        self.date_han_chot.setDate(QDate.currentDate())
        self.date_han_chot.setDisplayFormat("yyyy-MM-dd")

        self.btn_them = QPushButton("+ Thêm công việc")
        self.btn_them.clicked.connect(self.xu_ly_them)

        form_layout.addWidget(QLabel("Môn:"))
        form_layout.addWidget(self.cbo_mon)
        form_layout.addWidget(self.txt_ten_cv, stretch=2)
        form_layout.addWidget(QLabel("Hạn:"))
        form_layout.addWidget(self.date_han_chot)
        form_layout.addWidget(self.btn_them)

        main_layout.addLayout(form_layout)

        # --- Khu vực 2: Bảng danh sách công việc ---
        self.table = QTableWidget()
        self.table.setColumnCount(6)
        self.table.setHorizontalHeaderLabels(
            ["Mã CV", "Môn học", "Tên công việc", "Hạn chót", "Số giờ", "Trạng thái"]
        )
        self.table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        self.table.setEditTriggers(QTableWidget.NoEditTriggers)
        self.table.setSelectionBehavior(QTableWidget.SelectRows)
        self.table.setSelectionMode(QTableWidget.SingleSelection)
        self.table.setAlternatingRowColors(True)
        self.table.verticalHeader().setVisible(False)
        self.table.setStyleSheet("""
            QTableWidget {
                background-color: #ffffff;
                alternate-background-color: #f8fafc;
                gridline-color: #e2e8f0;
                font-size: 13px;
                selection-background-color: #3b82f6;
                selection-color: white;
            }
            QHeaderView::section {
                background-color: #1e293b;
                color: white;
                font-weight: bold;
                padding: 8px;
                border: none;
                border-right: 1px solid #334155;
            }
        """)
        main_layout.addWidget(self.table)

        # --- Khu vực 3: Cập nhật trạng thái, Cộng giờ học & Xóa ---
        action_layout = QHBoxLayout()

        self.cbo_trang_thai = QComboBox()
        self.cbo_trang_thai.addItems(["Chưa làm", "Đang làm", "Hoàn thành"])

        self.btn_cap_nhat = QPushButton("Cập nhật trạng thái")
        self.btn_cap_nhat.clicked.connect(self.xu_ly_cap_nhat)

        self.spin_gio = QDoubleSpinBox()
        self.spin_gio.setRange(0.25, 24.0)
        self.spin_gio.setSingleStep(0.5)
        self.spin_gio.setValue(1.0)
        self.spin_gio.setSuffix(" giờ")

        self.btn_cong_gio = QPushButton("+ Cộng giờ học")
        self.btn_cong_gio.clicked.connect(self.xu_ly_cong_gio)

        self.btn_xoa = QPushButton("Xóa công việc")
        self.btn_xoa.clicked.connect(self.xu_ly_xoa)

        action_layout.addWidget(QLabel("Trạng thái:"))
        action_layout.addWidget(self.cbo_trang_thai)
        action_layout.addWidget(self.btn_cap_nhat)
        action_layout.addSpacing(15)
        action_layout.addWidget(self.spin_gio)
        action_layout.addWidget(self.btn_cong_gio)
        action_layout.addStretch()
        action_layout.addWidget(self.btn_xoa)

        main_layout.addLayout(action_layout)

        # --- Khu vực 4: Thanh thống kê ---
        self.lbl_thong_ke = QLabel("Đang tải thống kê...")
        self.lbl_thong_ke.setStyleSheet(
            "font-weight: bold; padding: 8px; background-color: #e2e8f0; color: #1e293b; border-radius: 4px;"
        )
        main_layout.addWidget(self.lbl_thong_ke)

    def load_mon_hoc(self):
        self.cbo_mon.clear()
        for row in db.lay_danh_sach_mon():
            self.cbo_mon.addItem(row.TenMon, row.MaMon)

    def load_cong_viec(self):
        rows = db.lay_danh_sach_cong_viec()
        self.table.setRowCount(0)

        mau_trang_thai = {
            "Hoàn thành": (QColor("#dcfce7"), QColor("#166534")),  # Xanh lá
            "Đang làm":   (QColor("#fef9c3"), QColor("#854d0e")),  # Vàng cam
            "Chưa làm":   (QColor("#fee2e2"), QColor("#991b1b")),  # Đỏ nhạt
        }

        for row_idx, row in enumerate(rows):
            self.table.insertRow(row_idx)
            for col_idx, value in enumerate(row):
                item = QTableWidgetItem(str(value))

                if col_idx in (0, 3, 4, 5):
                    item.setTextAlignment(Qt.AlignCenter)

                if col_idx == 5 and str(value) in mau_trang_thai:
                    bg_color, text_color = mau_trang_thai[str(value)]
                    item.setBackground(bg_color)
                    item.setForeground(text_color)
                    font = QFont()
                    font.setBold(True)
                    item.setFont(font)

                self.table.setItem(row_idx, col_idx, item)

        self.load_thong_ke()

    def load_thong_ke(self):
        tk = db.thong_ke_cong_viec()
        self.lbl_thong_ke.setText(
            f"Tổng: {tk.TongCV} việc  |  "
            f"Hoàn thành: {tk.HoanThanh}  |  "
            f"Đang làm: {tk.DangLam}  |  "
            f"Chưa làm: {tk.ChuaLam}  |  "
            f"Tổng giờ học: {tk.TongGioHoc:.1f} giờ"
        )

    def lay_ma_cv_dang_chon(self):
        row = self.table.currentRow()
        if row < 0:
            QMessageBox.warning(self, "Chưa chọn dòng", "Vui lòng bấm chọn một công việc trong bảng trước!")
            return None
        return int(self.table.item(row, 0).text())

    def xu_ly_them(self):
        ma_mon = self.cbo_mon.currentData()
        ten_cv = self.txt_ten_cv.text().strip()
        han_chot = self.date_han_chot.date().toString("yyyy-MM-dd")

        if not ten_cv:
            QMessageBox.warning(self, "Thiếu thông tin", "Vui lòng nhập tên công việc!")
            return

        try:
            db.them_cong_viec(ma_mon, ten_cv, han_chot)
            self.txt_ten_cv.clear()
            self.load_cong_viec()
            QMessageBox.information(self, "Thành công", "Đã thêm công việc mới!")
        except Exception as e:
            QMessageBox.critical(self, "Lỗi SQL", f"Không thể thêm dữ liệu:\n{e}")

    def xu_ly_cap_nhat(self):
        ma_cv = self.lay_ma_cv_dang_chon()
        if ma_cv is None:
            return

        trang_thai_moi = self.cbo_trang_thai.currentText()
        try:
            db.cap_nhat_trang_thai(ma_cv, trang_thai_moi)
            self.load_cong_viec()
        except Exception as e:
            QMessageBox.critical(self, "Lỗi SQL", f"Không thể cập nhật trạng thái:\n{e}")

    def xu_ly_cong_gio(self):
        ma_cv = self.lay_ma_cv_dang_chon()
        if ma_cv is None:
            return

        so_gio = self.spin_gio.value()
        try:
            db.cong_gio_hoc(ma_cv, so_gio)
            self.load_cong_viec()
        except Exception as e:
            QMessageBox.critical(self, "Lỗi SQL", f"Không thể cập nhật số giờ:\n{e}")

    def xu_ly_xoa(self):
        ma_cv = self.lay_ma_cv_dang_chon()
        if ma_cv is None:
            return

        xac_nhan = QMessageBox.question(
            self,
            "Xác nhận xóa",
            f"Bạn có chắc chắn muốn xóa công việc mã {ma_cv} không?",
            QMessageBox.Yes | QMessageBox.No,
            QMessageBox.No
        )
        if xac_nhan == QMessageBox.Yes:
            try:
                db.xoa_cong_viec(ma_cv)
                self.load_cong_viec()
            except Exception as e:
                QMessageBox.critical(self, "Lỗi SQL", f"Không thể xóa dữ liệu:\n{e}")


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = StudyTrackerApp()
    window.show()
    sys.exit(app.exec_())
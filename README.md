# Tên dự án: Phân các yếu tố ảnh hưởng đến kết quả học tập môn Tiếng Bồ Đào Nha  
**Dự án môn: Phân tích dữ liệu bằng Python**  
**Trường Đại học Kinh tế - Đại học Đà Nẵng**
**Giảng viên hướng dẫn**: Nguyễn Văn Chức
**Lớp học phần**: MIS3041_49K21.1  
### Thành viên nhóm
- Phan Xuân Phương Ngân
- Đoàn Phan Linh Nhi
- Trần Ngọc Phương Nghi
- Hoàng Thị Minh Ngọc
**Thời gian thực hiện**: Tháng 03/2026

## Giới thiệu tổng quan dự án

Dự án này thực hiện **phân tích và dự đoán điểm cuối kỳ (G3)** môn Tiếng Bồ Đào Nha của học sinh trung học tại Bồ Đào Nha, dựa trên bộ dữ liệu công khai **Student Performance – Portuguese Language Dataset** từ UC Irvine Machine Learning Repository.

### Các nội dung chính
- Khám phá các yếu tố ảnh hưởng đến kết quả học tập (EDA – Exploratory Data Analysis).
- Xác định các biến quan trọng nhất tác động đến điểm G3.
- Tiền xử lý dữ liệu.
- Xây dựng và so sánh các mô hình hồi quy để dự đoán điểm G3.
- Phân tích kết quả và đưa ra khuyến nghị thực tiễn (Call to Action) nhằm cải thiện kết quả học tập.

### Bộ dữ liệu
- **Tên dataset**: Student Performance – Portuguese Language Dataset
- **Số lượng dòng**: 649 học sinh
- **Số lượng cột**: 33 biến
- **Biến mục tiêu**: G3 (Điểm cuối kỳ (0–20))
- **Link dataset**: (https://archive.ics.uci.edu/dataset/320/student+performance)

### Các bước chính trong dự án
1. **Mô tả và khám phá dữ liệu** (EDA)
   - Phân tích đơn biến & đa biến
   - Xác định mối quan hệ giữa G3 với các biến khác

2. **Tiền xử lý dữ liệu**
   - Không có missing values
   - Winsorization cho outliers của absences
   - Log transform cho absences (giảm skewness)
   - Binary encoding cho biến nhị phân, One-Hot Encoding cho biến nhiều nhóm
   - Chia train/test (80/20)
   - Feature Scaling bằng StandardScaler (mean ≈ 0, std = 1)

3. **Mô hình học máy**
   - Thử nghiệm: **Linear Regression**, **K-Nearest Neighbors**, **Random Forest**
   - Đánh giá: MAE, RMSE, R²
   - Mô hình tốt nhất: **Linear Regression** (R² ≈ 0.849, RMSE thấp nhất)

4. **Kết luận & Khuyến nghị (CTA)**
   - Theo dõi sớm điểm G1 & G2
   - Hỗ trợ học sinh từng trượt môn (failures ≥ 1)
   - Khuyến khích tự học 5–10 giờ/tuần
   - Đảm bảo truy cập internet
   - Giáo dục về lối sống lành mạnh (giảm tiêu thụ rượu ngày thường – Dalc)

### Cấu trúc thư mục dự án
student-performance-portuguese/
├── README.md                         # File giới thiệu tổng quan dự án, hướng dẫn cài đặt và chạy code
├── requirements.txt                  # Danh sách thư viện (tạo bằng pip freeze > requirements.txt)
│
├── data/
│   ├── unprocessed/                  # Dữ liệu thô, không chỉnh sửa
│   │   └── student-por.csv
│   └── processed/    
│       └── data_processing.xlsx       # Chứa dữ liệu đã qua tiền xử lý
│
├── notebooks/                        # Chứa các file Jupyter Notebook cho EDA, thử nghiệm nhanh
│   ├── 1.0-EDA.ipynb                 # Phân tích khám phá dữ liệu
│   └── 2.0-model-prototyping.ipynb   # Thử nghiệm, xây dựng và so sánh mô hình
│
├── src/                              # Mã nguồn chính
│   ├── data_processing.py            # Các hàm tiền xử lý dữ liệu
│   ├── train.py                      # Script huấn luyện mô hình & lưu model
│   └── predict.py                    # Script dự đoán từ mô hình đã lưu
│
├── models/                           # Thư mục lưu mô hình đã huấn luyện
│   └── linear_regression_model.pkl
│
└── reports/                          # Báo cáo, hình ảnh, biểu đồ
    ├── (các file ảnh .png)                      
    └── report_word.docx        # Báo cáo giữa kỳ

### Công nghệ & Thư viện sử dụng
(Đã được liệt kê trong file requirements.txt)

### Chạy dự án
1. Huấn luyện mô hình: Chạy src/predict.py
2. Dự đoán với mô hình: Chạy src/predict.py
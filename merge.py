import os

# Cấu hình: Thư mục gốc project và các thư mục/file cần bỏ qua
ROOT_DIR = "C:/Users/ACER PC/Desktop/Năm3/CNWEB/nodejs/labs/lab1/contactbook-backend" 
OUTPUT_FILE = 'full_project_code.txt'
IGNORE_DIRS = {'node_modules', 'vendor', '.git', '.idea', 'venv', '__pycache__', 'dist', 'build'}
IGNORE_EXTS = {'.png', '.jpg', '.jpeg', '.gif', '.ico', '.svg', '.zip', '.pdf', '.exe', '.dll'}

def merge_files():
    with open(OUTPUT_FILE, 'w', encoding='utf-8') as outfile:
        for subdir, dirs, files in os.walk(ROOT_DIR):
            # Lọc bỏ các thư mục không cần thiết
            dirs[:] = [d for d in dirs if d not in IGNORE_DIRS]
            
            for file in files:
                file_path = os.path.join(subdir, file)
                file_ext = os.path.splitext(file)[1].lower()

                # Bỏ qua các file ảnh/binary
                if file_ext in IGNORE_EXTS:
                    continue

                try:
                    with open(file_path, 'r', encoding='utf-8') as infile:
                        # Ghi header để AI biết đây là file nào
                        outfile.write(f"\n{'='*50}\n")
                        outfile.write(f"START FILE: {file_path}\n")
                        outfile.write(f"{'='*50}\n\n")
                        
                        outfile.write(infile.read())
                        
                        outfile.write(f"\n\nEND FILE: {file_path}\n")
                except Exception as e:
                    print(f"Skipping file {file_path} due to error: {e}")

    print(f"Đã gộp xong! File kết quả: {OUTPUT_FILE}")

if __name__ == "__main__":
    merge_files()
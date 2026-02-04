import os

folder_path = "" # 폴더 주소
old_text = "test" # 바꿀 텍스트
new_text = "punch_hole" # 바뀔 텍스트

# 시작 파일, 끝날 파일

for i in range(1, 90): 
    file_name = f"0_e_zfold4_s23ultra_{i:05d}_260106.txt"
    file_path = os.path.join(folder_path, file_name)

    with open(file_path, "r", encoding="utf-8") as f:
        content = f.read()

    content = content.replace(old_text, new_text)

    with open(file_path, "w", encoding="utf-8") as f:
        f.write(content)

    print(file_name)

import sys
import os

# 将当前目录添加到 python path 以便导入 src
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from src.parser import ResumeStructurer

def main():
    if len(sys.argv) < 2:
        print("Usage: python example_usage.py <path_to_resume_pdf>")
        print("Example: python example_usage.py my_resume.pdf")
        return

    pdf_path = sys.argv[1]
    
    print(f"Initializing parser...")
    structurer = ResumeStructurer()
    
    print(f"Parsing {pdf_path}...")
    # 注意：这需要配置好 config.yaml 且有有效的 API Key 才会真正调用 LLM
    # 否则只会提取文本
    profile = structurer.parse_from_file(pdf_path)
    
    if profile:
        print("\n=== Parsing Result ===")
        print(f"Name: {profile.basic_info.name}")
        print(f"Email: {profile.basic_info.email}")
        print(f"Education: {len(profile.education)} entries")
        print(f"Work Experience: {len(profile.work_experience)} entries")
        
        print("\n--- JSON Dump ---")
        # 打印部分 JSON 结果
        print(profile.model_dump_json(indent=2, exclude={'raw_text'}))
    else:
        print("Parsing failed.")

if __name__ == "__main__":
    main()


import sys
import os

sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from src.optimizer.content_optimizer import ContentOptimizer

def main():
    optimizer = ContentOptimizer()

    # 测试案例：一段写得比较随意的项目描述
    raw_text = """
    这个项目是做电商后台的。我主要负责写代码，用Python和Django。
    虽然遇到很多bug，但我都修好了。最后上线了，用户大概有几千个吧。
    """
    
    print("--- Original Text ---")
    print(raw_text.strip())
    print("\nOptimizing...")
    
    result = optimizer.optimize_text(raw_text, context_type="project_description")
    
    print("\n--- Optimized Text ---")
    print(result.optimized_text)
    
    print("\n--- Changes Made ---")
    for change in result.changes_made:
        print(f"- {change}")
        
    print(f"\nRisk Flag: {result.risk_flag}")

if __name__ == "__main__":
    main()


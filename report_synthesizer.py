import argparse
from datetime import datetime

def synthesize_report(production_file, sales_file, hr_file):
    """
    Reads raw text files from different departments and compiles a formatted report.
    """
    
    def read_file_safe(filepath):
        try:
            with open(filepath, 'r') as f:
                return f.read().strip()
        except FileNotFoundError:
            return "No data provided."

    production_data = read_file_safe(production_file)
    sales_data = read_file_safe(sales_file)
    hr_data = read_file_safe(hr_file)

    date_str = datetime.now().strftime("%B %d, %Y")
    
    report = f"""
# Transfopower Industries - Weekly Executive Brief
**Date:** {date_str}
**Prepared By:** Syed Asad Zulfiqar

---

## 1. Production Updates
{format_section(production_data)}

## 2. Sales & Business Development
{format_section(sales_data)}

## 3. HR & Administration
{format_section(hr_data)}

---

**Executive Summary / Key Actions Required:**
- Review critical production bottlenecks.
- Approve pending sales proposals > 5 Million PKR.
- Sign off on new hiring requests.

"""
    return report

def format_section(raw_text):
    """Formats raw text into a bulleted list if it isn't already."""
    lines = raw_text.split('\n')
    formatted = []
    for line in lines:
        line = line.strip()
        if not line:
            continue
        if line.startswith('-') or line.startswith('*'):
            formatted.append(line)
        else:
            formatted.append(f"- {line}")
    return "\n".join(formatted)

def main():
    parser = argparse.ArgumentParser(description="Transfopower Report Synthesizer")
    
    parser.add_argument("--production", help="Path to production update file", default="production.txt")
    parser.add_argument("--sales", help="Path to sales update file", default="sales.txt")
    parser.add_argument("--hr", help="Path to HR update file", default="hr.txt")
    parser.add_argument("--output", help="Output filename", default=f"Weekly_Report_{datetime.now().strftime('%Y%m%d')}.md")

    args = parser.parse_args()
    
    print("Synthesizing report from inputs...")
    report = synthesize_report(args.production, args.sales, args.hr)
    
    with open(args.output, "w") as f:
        f.write(report)
        
    print(f"Report generated successfully: {args.output}")
    print("-" * 30)
    print(report)
    print("-" * 30)

if __name__ == "__main__":
    main()

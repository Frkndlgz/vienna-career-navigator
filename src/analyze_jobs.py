from pathlib import Path
import pandas as pd

project_folder = Path(__file__).resolve().parent.parent
excel_file = project_folder / "data" / "raw_job_listings.xlsx"

if not excel_file.exists():
    raise FileNotFoundError(
        f"Excel dosyası bulunamadı: {excel_file}"
    )

df = pd.read_excel(excel_file)
df.columns = df.columns.str.strip()

print("\n--- VIENNA CAREER NAVIGATOR ---")
print(f"Toplam iş ilanı: {len(df)}")

df["Salary_Average"] = (
    df["Salary_Min"] + df["Salary_Max"]
) / 2

average_salary = df["Salary_Average"].mean()

print(f"Ortalama yıllık maaş: €{average_salary:,.0f}")

skill_columns = [
    "Excel",
    "SQL",
    "Power_BI",
    "Python",
    "Jira",
    "SAP",
]

print("\nEn çok aranan beceriler:")

for skill in skill_columns:
    required_count = (
        df[skill]
        .astype(str)
        .str.strip()
        .str.lower()
        .eq("yes")
        .sum()
    )

    percentage = required_count / len(df) * 100

    print(f"{skill}: {required_count} ilan (%{percentage:.0f})")

junior_jobs = df[
    df["Experience_Level"]
    .astype(str)
    .str.strip()
    .str.lower()
    .eq("junior")
]

print(f"\nJunior ilan sayısı: {len(junior_jobs)}")

no_german_jobs = df[
    df["German_Required"]
    .astype(str)
    .str.strip()
    .str.lower()
    .eq("no")
]

print(f"Almanca istemeyen ilan sayısı: {len(no_german_jobs)}")
print("\nAnaliz başarıyla tamamlandı.")

output_folder = project_folder / "output"
output_folder.mkdir(exist_ok=True)

cleaned_file = output_folder / "cleaned_job_listings.xlsx"
summary_file = output_folder / "skill_summary.csv"

df.to_excel(cleaned_file, index=False)

skill_summary = []

for skill in skill_columns:
    required_count = (
        df[skill]
        .astype(str)
        .str.strip()
        .str.lower()
        .eq("yes")
        .sum()
    )

    percentage = required_count / len(df) * 100

    skill_summary.append(
        {
            "Skill": skill,
            "Required_Count": required_count,
            "Percentage": round(percentage, 2),
        }
    )

skill_summary_df = pd.DataFrame(skill_summary)
skill_summary_df.to_csv(summary_file, index=False)

print(f"\nTemizlenmiş veri kaydedildi: {cleaned_file}")
print(f"Beceri özeti kaydedildi: {summary_file}")
from selenium import webdriver
from selenium.webdriver.common.by import By
import pandas as pd
import time

genes = [
    "BRAF","NTRK1","NTRK2","NTRK3","RET",
    "ERBB2","MTAP","NRG1","TP53","ARID1A",
    "CCNE1","CDK12","CDKN2A","FBXW7",
    "FGFR1","FGFR2","FGFR3","KRAS",
    "MDM2","MET","MTOR","NF1",
    "PIK3CA","PPP2R1A","PTEN"
]

results = []

driver = webdriver.Chrome()

for gene in genes:

    try:
        print(f"\nProcessing {gene}...")

        driver.get("https://www.genome.jp/kegg/pathway.html")

        time.sleep(2)

        # Enter gene
        search_box = driver.find_element(By.NAME, "keyword")
        search_box.clear()
        search_box.send_keys(gene)

        # Click Go
        driver.find_element(
            By.XPATH,
            "//input[@type='submit']"
        ).click()

        time.sleep(4)

        rows = driver.find_elements(By.TAG_NAME, "tr")

        for row in rows:

            cols = row.find_elements(By.TAG_NAME, "td")

            # Must contain 6 columns
            if len(cols) >= 4:

                entry = cols[0].text.strip()

                # Ignore non-pathway rows
                if not entry.startswith("map"):
                    continue

                name = cols[2].text.strip()

                description = cols[3].text.strip()

                results.append({
                    "Gene": gene,
                    "Entry": entry,
                    "Name": name,
                    "Description": description
                })

        print(f"Completed: {gene}")

    except Exception as e:
        print(f"Error for {gene}: {e}")

driver.quit()

# Create dataframe
df = pd.DataFrame(results)

# Save Excel
output_file = "KEGG_Pathways.xlsx"

df.to_excel(output_file, index=False)

print("\n================================")
print("Rows Collected:", len(df))
print("Excel Saved:", output_file)
print("================================")

print(df.head())
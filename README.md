# 📱 Flipkart Mobile Market & Pricing Analysis

An end-to-end data analysis project exploring smartphone pricing, brand dominance, discounting strategies, and customer ratings across 3,000+ Flipkart listings using **Python (Pandas)** and **Tableau**.

🔗 **[View Interactive Dashboard on Tableau Public]([https://tableau.com](https://public.tableau.com/views/FlipkartSalesAnalysis_17986129840140/FlipkartMobileMarketAndPricingAnalysis?:language=en-US&:sid=&:redirect=auth&:display_count=n&:origin=viz_share_link))**

---

## 📊 Dashboard Preview
![Flipkart Mobile Market & Pricing Dashboard](Screenshot%202026-12-30%20140823.png)

---

## 🛠️ Tools & Workflow
1. **Data Cleaning & Feature Engineering (`main.py`):**
   - Loaded and deduplicated the raw Flipkart mobile dataset using **Pandas**.
   - Standardized brand and spec text formats and handled missing values in `Memory`, `Storage`, and `Rating`.
   - Engineered new analytical features: **`Discount Amount`**, **`Discount %`**, and **`Price Segment`** (`Budget <15k`, `Mid-Range 15k-30k`, `Flagship >30k`).
2. **Data Visualization (`Tableau Public`):**
   - Built an interactive executive dashboard featuring KPI cards, brand catalog volume vs. rating comparisons, a quadrant scatter plot for discount strategy, and RAM distribution across price tiers.
   - Enabled cross-filtering so users can click any brand to dynamically filter all KPIs and charts.

---

## 💡 Key Business Insights
- **Catalog Dominance:** Budget smartphones (`<₹15k`) account for over 50% of all Flipkart listings, heavily concentrated in `2 GB` to `4 GB` RAM configurations.
- **Organic Brand Strength:** Brands like **Google Pixel** and **Xiaomi** maintain high average customer ratings (`>4.2`) while offering minimal discounts (`<6%`), showing strong product-led demand.
- **Discount-Driven Challengers:** Value brands such as **Poco**, **iQOO**, and **Realme** leverage higher average discounts (`9%–14%`) to sustain strong customer ratings (`4.25–4.40`).
- **Diminishing Returns on Heavy Discounts:** Certain brands offering steep discounts (`>10%`) still trail the category average rating (`~4.05`), proving price cuts alone do not guarantee higher customer satisfaction.

---

## 📂 Repository Structure
- `main.py` — Python (Pandas) script for data cleaning and feature engineering
- `Flipkart_Mobiles_Cleaned.csv` — Processed dataset ready for BI visualization
- `Screenshot 2026-12-30 140823.png` — Dashboard preview image

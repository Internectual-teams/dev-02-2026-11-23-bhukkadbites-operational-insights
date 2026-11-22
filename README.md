# BhukkadBites Operational Insights

**Team-Beta** · Internectual Project Team · Sprint 2026-11-23 to 2026-11-29

## Client: BhukkadBites

BhukkadBites is a rapidly growing food delivery startup operating across several Indian cities. While we process thousands of orders daily, our operations team struggles to quickly get actionable insights from the sheer volume of customer feedback and to proactively detect unusual order patterns. Our goal is to leverage data and AI to make our operations more efficient and customer-centric, reducing response times to issues and mitigating potential fraud.

**Sprint goal:** Develop initial components for analyzing customer feedback and identifying order anomalies to improve delivery operations.

## Team and parts

- **Rahethunnisa Mohammad**: Customer Feedback Data Preparation & Analysis (integration owner this week)

- **Rahul vinay**: AI Feedback Categorizer

- **Ramineni Revanth Kumar**: Order Anomaly Detection Script

## Contract between the parts

## Repository Structure

```
internectual-bhukkadbites/
├── README.md
├── data-analytics-feedback/
│   ├── raw_feedback.csv
│   └── processed_feedback_summary.csv
├── ai-feedback-categorizer/
│   ├── categorize_feedback.py
│   └── categorized_feedback.json
└── python-anomaly-detector/
    ├── order_transactions.json
    └── flagged_anomalies.json
```

## Interfaces

### 1. AI Feedback Categorizer (ai-feedback-categorizer/categorize_feedback.py)
*   **Input:** `raw_feedback.csv` (produced by Data Analytics, see Shared files)
*   **Output:** `categorized_feedback.json`
    *   **Format:** JSON array of objects, where each object has:
        ```json
        {
          "feedback_id": "FB12345",
          "customer_rating": 3,
          "comment": "Food was cold and late.",
          "category": "Delivery Issue",
          "sentiment": "Negative"
        }
        ```

### 2. Python Anomaly Detector (python-anomaly-detector/anomaly_detector.py)
*   **Input:** `order_transactions.json` (created by Python Dev, see Shared files)
*   **Output:** `flagged_anomalies.json`
    *   **Format:** JSON array of objects, where each object has:
        ```json
        {
          "order_id": "ORD98765",
          "customer_id": "CUST001",
          "total_amount": 500.0,
          "delivery_distance_km": 25.5,
          "flagged_reason": "Unusually high delivery distance for order value."
        }
        ```

### Shared files

| File Name                | Produced by Part          | Used by Parts                | Ready by Day | Sample Copy Each Consumer Starts With |
| :----------------------- | :------------------------ | :--------------------------- | :----------- | :------------------------------------ |
| `raw_feedback.csv`       | Data Analytics            | AI Feedback Categorizer      | 2            | `feedback_id,customer_rating,comment
FB001,4,"Great food!"
FB002,2,"Driver was rude."` |
| `order_transactions.json` | Python Development        | -                            | 2            | `[{"order_id": "ORD101", "customer_id": "CUST001", "total_amount": 250, "delivery_distance_km": 5.2, "timestamp": "2023-10-26T10:00:00Z"}]` |

## How to Run Together

1.  **Clone the repository:** `git clone <your-repo-link>`
2.  **Navigate to the project root:** `cd internectual-bhukkadbites`
3.  **Data Analytics part:**
    *   Go to `data-analytics-feedback/`.
    *   Ensure `raw_feedback.csv` is present (or create a sample as specified).
    *   Run the relevant scripts to generate `processed_feedback_summary.csv`.
4.  **Python Development part:**
    *   Go to `python-anomaly-detector/`.
    *   Ensure `order_transactions.json` is present (or create a sample as specified).
    *   Run `python anomaly_detector.py` to generate `flagged_anomalies.json`.
5.  **AI Feedback Categorizer part:**
    *   Go to `ai-feedback-categorizer/`.
    *   Ensure `raw_feedback.csv` is present (or create a sample as specified).
    *   Run `python categorize_feedback.py` to generate `categorized_feedback.json`.
6.  **Integration (Rahethunnisa):** The integration script will combine the outputs or present them as a consolidated view. Follow the `README.md` in the root for final integration steps.


## How we work

1. Create a branch named after your ticket key (for example `aiml-07-w5-02`). Never push directly to `main`.

2. Build your ticket in your part's folder. Commit often with clear messages.

3. Open a pull request into `main` and submit the PR link on your ticket in the Internectual workspace.

4. Review one teammate's pull request every week (comment and approve).

5. The integration owner merges approved pull requests, makes everything run together, updates this README with run steps and the live demo link.



_This repository is private during the sprint and becomes public afterwards so you can show it in your portfolio._
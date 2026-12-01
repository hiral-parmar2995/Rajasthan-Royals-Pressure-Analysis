# 🏏 T20 Player Performance Under Pressure

### Identifying the Most Reliable Batters and Bowlers in High-Pressure T20 Situations

A data-driven cricket analytics project that evaluates how T20 players perform when match outcomes are most sensitive to the next delivery.

## Live Demo :  
 [Demo](https://player-performance-under-pressure.netlify.app/)

## 📌 Project Overview

This project identifies the most reliable batters and bowlers under pressure using ball-by-ball cricket data from IPL, other T20 leagues, and T20 Internationals.

Instead of relying only on conventional statistics such as batting average, strike rate, and bowling economy, the analysis measures player performance against context-matched expectations.

The objective is to identify players who consistently deliver value when the match is on the line.

## 📊 Dataset

- Matches analysed: 867
- Deliveries analysed: 200,961
- Period: 2022–2026
- Formats: IPL, other T20 leagues, and T20Is
- High-pressure deliveries identified: 39,938

## 🧠 Methodology

The analysis follows a data-driven approach:

1. **Win Probability Modelling:** Gradient-boosted models estimate the batting side's win probability for each delivery.
2. **Pressure Measurement:** A leverage index measures how much the next delivery can change the match's win probability.
3. **High-Pressure Identification:** The top 25% of live-match deliveries by leverage are classified as high-pressure situations.
4. **Context-Based Evaluation:** Players are compared with average performance in similar match situations.
5. **Empirical-Bayes Shrinkage:** Player ratings are adjusted to reduce the influence of small samples.
6. **Reliability Testing:** Bootstrap resampling and 13 sensitivity variations evaluate ranking stability.

## 🏆 Key Results

### Top 10 Batters

| Rank | Player | Shrunk Value |
|---|---|---:|
| 1 | Phil Salt | 19.6 |
| 2 | Yashasvi Jaiswal | 14.6 |
| 3 | Tilak Varma | 16.1 |
| 4 | Travis Head | 14.5 |
| 5 | Sam Curran | 10.9 |
| 6 | Abhishek Sharma | 18.9 |
| 7 | Ryan Rickelton | 11.1 |
| 8 | Daryl Mitchell | 10.8 |
| 9 | Krunal Pandya | 6.2 |
| 10 | Cameron Green | 10.8 |

### Top 10 Bowlers

| Rank | Player | Shrunk Value |
|---|---|---:|
| 1 | Josh Hazlewood | 9.1 |
| 2 | Rashid Khan | 7.3 |
| 3 | Mujeeb Ur Rahman | 6.5 |
| 4 | Krunal Pandya | 6.1 |
| 5 | Avesh Khan | 4.8 |
| 6 | Shaheen Afridi | 6.5 |
| 7 | Axar Patel | 4.9 |
| 8 | Bhuvneshwar Kumar | 6.3 |
| 9 | Jasprit Bumrah | 6.3 |
| 10 | Nathan Ellis | 5.0 |

*Note: Rankings are based on a combined pressure-performance and change-from-normal-performance score. Shrunk values are not conventional batting or bowling averages.*

## 🔍 Important Findings

- Yashasvi Jaiswal ranks among the leading batters under pressure.
- Phil Salt ranks first among batters in the final ranking.
- Josh Hazlewood ranks first among bowlers.
- Rashid Khan and Mujeeb Ur Rahman also feature prominently.
- Pressure performance is only weakly repeatable in the dataset, highlighting the importance of uncertainty and sample-size adjustments.
- The analysis distinguishes consistent performance from rankings that depend heavily on modelling assumptions.

## ⚖️ Reliability and Limitations

The split-half rank correlations are:

- Batters: 0.14
- Bowlers: 0.11

These results suggest that pressure performance is not a highly stable individual skill in this dataset.

The rankings should therefore be interpreted as evidence-based estimates rather than definitive player rankings.

Other limitations include the absence of venue, pitch, weather, fielding, and partner effects.

## 🛠️ Tools and Techniques

- Google Colab
- Python
- Machine Learning
- Gradient Boosting
- Win Probability Modelling
- Statistical Analysis
- Empirical-Bayes Estimation
- Bootstrap Resampling
- Data Visualization

## 📁 Project Structure

```text
T20-Player-Performance-Under-Pressure/
│
├── T20_Pressure_Analysis.ipynb
├── README.md
├── requirements.txt
├── data/
└── reports/
```

*Adjust the filenames and folders to match the actual uploaded notebook and files.*

## ▶️ How to Run

1. Clone this repository.
2. Open the notebook using Google Colab or Jupyter Notebook.
3. Upload or configure access to the required dataset.
4. Install the dependencies listed in `requirements.txt`.
5. Run the notebook cells to reproduce the analysis.

## 🏏 Relevance to Rajasthan Royals

The findings can support cricket decision-making by highlighting players who have demonstrated strong performance in high-leverage situations.

Players such as Yashasvi Jaiswal and other highly ranked performers can be examined further in the context of team composition and pressure-handling ability.

This is a league-wide T20 analysis, not an exclusive statistical assessment of Rajasthan Royals.

## 👩‍💻 Author

Hiral Parmar

GitHub: https://github.com/hiral-parmar2995

---

*This project was prepared for SupeRR Selector Season 2 – Round 1.*

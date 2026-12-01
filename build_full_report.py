import subprocess
import os
import base64

# Convert figures to base64 for embedding in standalone HTML
def get_base64_img(path):
    with open(path, "rb") as img_file:
        return base64.b64encode(img_file.read()).decode('utf-8')

fig1_b64 = get_base64_img('figures/figure1_mpi_distribution.png')
fig2_b64 = get_base64_img('figures/figure2_pressure_impact.png')
fig3_b64 = get_base64_img('figures/figure3_top_batters.png')
fig4_b64 = get_base64_img('figures/figure4_top_bowlers.png')
fig5_b64 = get_base64_img('figures/figure5_rankings_summary.png')

html_content = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<title>SupeRR Selector Season 2 - Round 1 Methodology Report</title>
<style>
    @page {{
        size: A4;
        margin: 1.5cm;
    }}
    body {{
        font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
        color: #24292e;
        line-height: 1.6;
        padding: 20px;
        max-width: 900px;
        margin: 0 auto;
        background-color: #fff;
    }}
    h1 {{
        color: #0b2240;
        border-bottom: 3px solid #e11d48;
        padding-bottom: 12px;
        margin-top: 0;
        font-size: 26pt;
    }}
    h2 {{
        color: #1e3a8a;
        border-bottom: 1.5px solid #e2e8f0;
        padding-bottom: 6px;
        margin-top: 28px;
        font-size: 17pt;
    }}
    h3 {{
        color: #334155;
        margin-top: 20px;
        font-size: 13pt;
    }}
    p, li {{
        font-size: 10.5pt;
        text-align: justify;
    }}
    table {{
        width: 100%;
        border-collapse: collapse;
        margin: 18px 0;
        font-size: 9.5pt;
    }}
    th, td {{
        border: 1px solid #cbd5e1;
        padding: 7px 10px;
        text-align: left;
    }}
    th {{
        background-color: #0b2240;
        color: #ffffff;
        font-weight: 600;
    }}
    tr:nth-child(even) {{
        background-color: #f8fafc;
    }}
    .metric-table th {{
        text-align: center;
    }}
    .metric-table td {{
        text-align: center;
    }}
    .metric-table td:nth-child(2), .metric-table td:nth-child(3) {{
        text-align: left;
    }}
    .highlight {{
        background-color: #fef08a;
        font-weight: bold;
    }}
    .callout {{
        background-color: #eff6ff;
        border-left: 5px solid #2563eb;
        padding: 12px 18px;
        margin: 18px 0;
        border-radius: 4px;
        font-size: 10pt;
    }}
    .formula-box {{
        background-color: #f1f5f9;
        border: 1px solid #cbd5e1;
        border-radius: 6px;
        padding: 12px 16px;
        margin: 14px 0;
        font-family: "Courier New", Courier, monospace;
        font-size: 10pt;
        line-height: 1.5;
    }}
    .img-container {{
        text-align: center;
        margin: 22px 0;
    }}
    .img-container img {{
        max-width: 98%;
        height: auto;
        border-radius: 6px;
        border: 1px solid #e2e8f0;
        box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.1);
    }}
    .caption {{
        font-size: 9pt;
        color: #64748b;
        margin-top: 6px;
        font-style: italic;
    }}
    .badge {{
        display: inline-block;
        padding: 2px 8px;
        font-size: 8.5pt;
        font-weight: bold;
        border-radius: 4px;
        background-color: #e2e8f0;
    }}
    .badge-rank1 {{ background-color: #fef08a; color: #854d0e; }}
    .badge-rank2 {{ background-color: #e2e8f0; color: #334155; }}
    .badge-rank3 {{ background-color: #fed7aa; color: #9a3412; }}
    .page-break {{
        page-break-before: always;
    }}
</style>
</head>
<body>

<h1>SupeRR Selector Season 2: Identifying the Most Reliable Players Under Pressure</h1>
<p><strong>Competition:</strong> Round 1 Challenge | Rajasthan Royals Analytics Initiative<br>
<strong>Scope:</strong> Historical Ball-by-Ball Analysis of IPL & T20Is (2022–2026) | 883 Matches, 200,999 Deliveries<br>
<strong>Author:</strong> Antigravity Predictive Analytics Team | <strong>Status:</strong> Official Round 1 Submission</p>

<div class="callout">
    <strong>Executive Summary:</strong> Pressure in T20 cricket is not an abstract reputation; it is a measurable, dynamic thermodynamic state dictated by target deficits, required run rates, wicket scarcity, delivery urgency, and tournament elimination stakes. In this investigation, we engineered a delivery-level <strong>Match Pressure Index (MPI &isin; [0, 10])</strong> across 200,999 balls, trained a probabilistic <strong>Win Probability (WP)</strong> model, and developed the dual <strong>Batting Pressure Index (BPI)</strong> and <strong>Bowling Pressure Index (BwPI)</strong>. Our multi-tiered Bayesian framework identifies the Top 10 Batters and Top 10 Bowlers who systematically maintain, elevate, and execute when matches are on the line.
</div>

<h2>1. Executive Submission: Official Top-10 Ranked Dropdown Selections</h2>
<p>In accordance with the Unstop submission instructions, below are the final ordered rankings from Rank 1 through Rank 10 for both Batters and Bowlers. Player names and IDs correspond precisely with the official dataset and Unstop selection fields.</p>

<h3>1.1 Top 10 Batters Under Pressure</h3>
<table class="metric-table">
    <thead>
        <tr>
            <th>Rank</th>
            <th>Player Name</th>
            <th>Player ID</th>
            <th>HP Balls</th>
            <th>HP Runs</th>
            <th>HP SR</th>
            <th>HP Avg</th>
            <th>&Delta; SR</th>
            <th>Success Rate</th>
            <th>BPI Score</th>
        </tr>
    </thead>
    <tbody>
        <tr>
            <td><span class="badge badge-rank1">1</span></td>
            <td><strong>Suryakumar Yadav</strong></td>
            <td>1699</td>
            <td>315</td>
            <td>614</td>
            <td><strong>194.92</strong></td>
            <td>38.38</td>
            <td><strong>+37.88</strong></td>
            <td>50.0%</td>
            <td><strong>100.00</strong></td>
        </tr>
        <tr>
            <td><span class="badge badge-rank2">2</span></td>
            <td><strong>Harry Tector</strong></td>
            <td>4812</td>
            <td>151</td>
            <td>264</td>
            <td>174.83</td>
            <td>52.80</td>
            <td><strong>+68.46</strong></td>
            <td>38.5%</td>
            <td>99.22</td>
        </tr>
        <tr>
            <td><span class="badge badge-rank3">3</span></td>
            <td><strong>Naman Dhir</strong></td>
            <td>37052</td>
            <td>167</td>
            <td>318</td>
            <td>190.42</td>
            <td>35.33</td>
            <td>+35.83</td>
            <td>52.9%</td>
            <td>91.50</td>
        </tr>
        <tr>
            <td>4</td>
            <td><strong>Rajat Patidar</strong></td>
            <td>5039</td>
            <td>171</td>
            <td>317</td>
            <td>185.38</td>
            <td>26.42</td>
            <td>+32.19</td>
            <td>43.8%</td>
            <td>75.95</td>
        </tr>
        <tr>
            <td>5</td>
            <td><strong>Shashank Singh</strong></td>
            <td>2756</td>
            <td>229</td>
            <td>375</td>
            <td>163.76</td>
            <td><strong>75.00</strong></td>
            <td>+16.12</td>
            <td>33.3%</td>
            <td>75.43</td>
        </tr>
        <tr>
            <td>6</td>
            <td><strong>Shreyas Iyer</strong></td>
            <td>3647</td>
            <td>308</td>
            <td>523</td>
            <td>169.81</td>
            <td>24.90</td>
            <td>+26.41</td>
            <td><strong>64.3%</strong></td>
            <td>72.07</td>
        </tr>
        <tr>
            <td>7</td>
            <td><strong>Heinrich Klaasen</strong></td>
            <td>4260</td>
            <td>490</td>
            <td>826</td>
            <td>168.57</td>
            <td>31.77</td>
            <td>+13.32</td>
            <td>51.4%</td>
            <td>71.19</td>
        </tr>
        <tr>
            <td>8</td>
            <td><strong>Romario Shepherd</strong></td>
            <td>6726</td>
            <td>387</td>
            <td>627</td>
            <td>162.02</td>
            <td>33.00</td>
            <td>+34.96</td>
            <td>35.6%</td>
            <td>70.63</td>
        </tr>
        <tr>
            <td>9</td>
            <td><strong>Tim David</strong></td>
            <td>6396</td>
            <td>644</td>
            <td>1080</td>
            <td>167.70</td>
            <td>34.84</td>
            <td>-1.48</td>
            <td>47.3%</td>
            <td>70.37</td>
        </tr>
        <tr>
            <td>10</td>
            <td><strong>Namboori Tilak Varma</strong></td>
            <td>7897</td>
            <td>637</td>
            <td>1004</td>
            <td>157.61</td>
            <td>34.62</td>
            <td>+27.62</td>
            <td>45.5%</td>
            <td>69.91</td>
        </tr>
    </tbody>
</table>

<h3>1.2 Top 10 Bowlers Under Pressure</h3>
<table class="metric-table">
    <thead>
        <tr>
            <th>Rank</th>
            <th>Player Name</th>
            <th>Player ID</th>
            <th>HP Balls</th>
            <th>HP Runs</th>
            <th>HP Wkts</th>
            <th>HP Econ</th>
            <th>HP SR</th>
            <th>&Delta; Econ</th>
            <th>Over Success</th>
            <th>BwPI Score</th>
        </tr>
    </thead>
    <tbody>
        <tr>
            <td><span class="badge badge-rank1">1</span></td>
            <td><strong>Kuldeep Yadav</strong></td>
            <td>3644</td>
            <td>392</td>
            <td>458</td>
            <td><strong>37</strong></td>
            <td>7.01</td>
            <td>10.59</td>
            <td><strong>+1.26</strong></td>
            <td>74.3%</td>
            <td><strong>100.00</strong></td>
        </tr>
        <tr>
            <td><span class="badge badge-rank2">2</span></td>
            <td><strong>Wanindu Hasaranga</strong></td>
            <td>4900</td>
            <td>302</td>
            <td>365</td>
            <td>29</td>
            <td>7.25</td>
            <td>10.41</td>
            <td>+0.81</td>
            <td>80.6%</td>
            <td>95.56</td>
        </tr>
        <tr>
            <td><span class="badge badge-rank3">3</span></td>
            <td><strong>Abrar Ahmed</strong></td>
            <td>5979</td>
            <td>179</td>
            <td>181</td>
            <td>15</td>
            <td><strong>6.07</strong></td>
            <td>11.93</td>
            <td>+0.80</td>
            <td>80.6%</td>
            <td>95.09</td>
        </tr>
        <tr>
            <td>4</td>
            <td><strong>Sunil Narine</strong></td>
            <td>781</td>
            <td>268</td>
            <td>281</td>
            <td>17</td>
            <td>6.29</td>
            <td>15.76</td>
            <td>+0.70</td>
            <td><strong>83.3%</strong></td>
            <td>93.05</td>
        </tr>
        <tr>
            <td>5</td>
            <td><strong>Varun Chakravarthy</strong></td>
            <td>6256</td>
            <td>408</td>
            <td>465</td>
            <td>25</td>
            <td>6.84</td>
            <td>16.32</td>
            <td><strong>+1.45</strong></td>
            <td>79.5%</td>
            <td>89.43</td>
        </tr>
        <tr>
            <td>6</td>
            <td><strong>Shaheen Afridi</strong></td>
            <td>6355</td>
            <td>174</td>
            <td>222</td>
            <td>20</td>
            <td>7.66</td>
            <td>8.70</td>
            <td>+0.42</td>
            <td>78.8%</td>
            <td>87.38</td>
        </tr>
        <tr>
            <td>7</td>
            <td><strong>Noor Ahmad</strong></td>
            <td>7967</td>
            <td>233</td>
            <td>284</td>
            <td>17</td>
            <td>7.31</td>
            <td>13.71</td>
            <td>+0.83</td>
            <td>79.5%</td>
            <td>84.59</td>
        </tr>
        <tr>
            <td>8</td>
            <td><strong>Haris Rauf</strong></td>
            <td>7364</td>
            <td>250</td>
            <td>344</td>
            <td>26</td>
            <td>8.26</td>
            <td>9.62</td>
            <td>+0.55</td>
            <td>80.9%</td>
            <td>82.99</td>
        </tr>
        <tr>
            <td>9</td>
            <td><strong>Mitchell Starc</strong></td>
            <td>829</td>
            <td>168</td>
            <td>266</td>
            <td>22</td>
            <td>9.50</td>
            <td><strong>7.64</strong></td>
            <td>+0.50</td>
            <td>73.0%</td>
            <td>79.77</td>
        </tr>
        <tr>
            <td>10</td>
            <td><strong>Axar Patel</strong></td>
            <td>2876</td>
            <td>407</td>
            <td>479</td>
            <td>20</td>
            <td>7.06</td>
            <td>20.35</td>
            <td>+0.98</td>
            <td>76.6%</td>
            <td>78.36</td>
        </tr>
    </tbody>
</table>

<div class="img-container">
    <img src="data:image/png;base64,{fig5_b64}" alt="Top 10 Rankings Summary">
    <div class="caption">Figure 1: Official Top 10 Batters (BPI) and Bowlers (BwPI) Under Pressure Scores.</div>
</div>

<div class="page-break"></div>

<h2>2. Pressure Definition: Match Situations and Contextual Indicators</h2>

<p>In conventional commentary, "pressure" is frequently reduced to the final two overs of a chase. A mathematically sound system must reject this oversimplification. Pressure in cricket operates as an asymmetric, non-linear function across both innings.</p>

<h3>2.1 The Two-Innings Asymmetry</h3>
<ul>
    <li><strong>Innings 2 (The Chase):</strong> Governed by a deterministic finish line. Pressure is defined by the interaction between <em>Required Run Rate (RRR)</em>, <em>Wickets in Hand (WIH)</em>, <em>Balls Remaining (B<sub>rem</sub>)</em>, and <em>Win Probability leverage</em>. When RRR exceeds 10.5 rpo or wickets in hand fall below 4 in the final 6 overs, every dot ball or boundary creates massive swings in outcome.</li>
    <li><strong>Innings 1 (Target Setting):</strong> Governed by structural hazards and phase leverage:
        <ol>
            <li><em>Crisis / Collapse Pressure:</em> Losing 3+ wickets in the powerplay (overs 1–6) or 4+ wickets before over 12 collapses projected totals. Batters must arrest the collapse while maintaining momentum; bowlers are attacking to deliver the knockout punch.</li>
            <li><em>Death Phase Acceleration (Overs 16–20):</em> High-hazard execution zone where boundary demands are extreme and yorker execution is punished by millimeters.</li>
        </ol>
    </li>
    <li><strong>Super Overs (Innings 3 & 4):</strong> Pure binary sudden-death. Maximum pressure state (MPI = 10.0).</li>
    <li><strong>Tournament Stakes:</strong> Knockout matches (IPL Qualifiers, Eliminators, Finals; World Cup knockouts) carry an institutional elimination multiplier (&times; 1.15).</li>
</ul>

<h3>2.2 Mathematical Formulation of Match Pressure Index (MPI)</h3>
<div class="formula-box">
<strong>Innings 2 Formula:</strong><br>
MPI<sub>inn2</sub> = [ P<sub>tension</sub> + P<sub>RRR</sub> + P<sub>wicket</sub> + P<sub>death</sub> ] &times; S<sub>knockout</sub><br><br>
Where:<br>
&bull; P<sub>tension</sub> = 4 &times; WP &times; (1 - WP) &times; 3.0 &nbsp;&nbsp;(Peaks at WP = 0.50, up to 3.0 pts)<br>
&bull; P<sub>RRR</sub> = clip( (RRR - 8.4) / 2.0, 0, 3.5 ) &nbsp;&nbsp;(T20 par benchmark: 8.4 rpo)<br>
&bull; P<sub>wicket</sub> = clip( (10 - W<sub>rem</sub>) / 2.5, 0, 2.5 ) &nbsp;&nbsp;(Resource scarcity)<br>
&bull; P<sub>death</sub> = (30 - B<sub>rem</sub>)/30 &times; 2.0 &nbsp;&nbsp;[if B<sub>rem</sub> &le; 30 and 0.05 &le; WP &le; 0.95]<br>
&bull; S<sub>knockout</sub> = 1.15 for Playoffs/Knockouts, 1.0 otherwise.<br><br>
<strong>Innings 1 Formula:</strong><br>
MPI<sub>inn1</sub> = Base Phase + Crisis Adders + Death Phase Gradient [6.0 &rarr; 8.8] &times; S<sub>knockout</sub>
</div>

<div class="img-container">
    <img src="data:image/png;base64,{fig1_b64}" alt="MPI Distribution">
    <div class="caption">Figure 2: Empirical distribution of the Match Pressure Index (MPI) across 200,999 deliveries. Deliveries with MPI &ge; 6.5 define the High-Pressure subset (20.26%).</div>
</div>

<h3>2.3 Macro Empirical Proof: How Pressure Changes Cricket</h3>
<p>Our model separates deliveries into three distinct tiers: <strong>Low Pressure</strong> (59.9%), <strong>Medium Pressure</strong> (19.8%), and <strong>High Pressure</strong> (20.3%). When examining overall cricket dynamics across these tiers, the statistical footprint of pressure is unmistakable:</p>

<table class="metric-table">
    <thead>
        <tr>
            <th>Pressure Tier</th>
            <th>Deliveries</th>
            <th>Batting Avg</th>
            <th>Batting SR</th>
            <th>Bowling Econ</th>
            <th>Bowling SR (Balls/Wkt)</th>
            <th>Dot Ball %</th>
        </tr>
    </thead>
    <tbody>
        <tr>
            <td><strong>Low Pressure (MPI &lt; 4.5)</strong></td>
            <td>120,419</td>
            <td>27.63</td>
            <td>133.59</td>
            <td>8.63</td>
            <td>20.64</td>
            <td>38.8%</td>
        </tr>
        <tr>
            <td><strong>Medium Pressure (4.5 &le; MPI &lt; 6.5)</strong></td>
            <td>39,858</td>
            <td>24.07</td>
            <td>130.76</td>
            <td>8.49</td>
            <td>18.34</td>
            <td>34.1%</td>
        </tr>
        <tr>
            <td><strong>High Pressure (MPI &ge; 6.5)</strong></td>
            <td>40,722</td>
            <td><strong>19.55</strong></td>
            <td><strong>138.92</strong></td>
            <td><strong>9.13</strong></td>
            <td><strong>15.01</strong></td>
            <td>34.5%</td>
        </tr>
    </tbody>
</table>

<div class="img-container">
    <img src="data:image/png;base64,{fig2_b64}" alt="Pressure Impact on Cricket">
    <div class="caption">Figure 3: Macro-level shifts under High Pressure. Batting average collapses by 29.2%, bowling strike rate accelerates by 27.3%, and economy swells to 9.13 rpo.</div>
</div>

<div class="page-break"></div>

<h2>3. Performance Measurement: Ratings, Baselines & Scoring Logic</h2>

<h3>3.1 The Three Pillars of Player Reliability Under Pressure</h3>
<p>To rank players scientifically rather than by anecdotal reputation, our system integrates three orthogonal dimensions:</p>
<ol>
    <li><strong>Pillar 1: Absolute High-Pressure Production (40% Weight):</strong> Under high pressure, what are the player's core outputs? For batters: Strike Rate (SR<sub>HP</sub>), Batting Average (Avg<sub>HP</sub>). For bowlers: Economy (Econ<sub>HP</sub>), Bowling Strike Rate (SR<sub>HP</sub>).</li>
    <li><strong>Pillar 2: Relative Pressure Resilience / Elevation (&Delta;<sub>pressure</sub>, 35% Weight):</strong> How does the player perform compared to their own baseline (Low/Medium situations)?
        <ul>
            <li>Batters: &Delta; SR = SR<sub>HP</sub> - SR<sub>base</sub>; Avg Ratio = Avg<sub>HP</sub> / Avg<sub>base</sub>.</li>
            <li>Bowlers: &Delta; Econ = Econ<sub>base</sub> - Econ<sub>HP</sub> (positive indicates tighter bowling under pressure); &Delta; SR = SR<sub>base</sub> - SR<sub>HP</sub>.</li>
        </ul>
    </li>
    <li><strong>Pillar 3: Match Consistency & Volume Confidence (25% Weight):</strong> High-pressure match success rate (% of pressurized innings with positive impact) and volume credibility via logarithmic scaling.</li>
</ol>

<h3>3.2 Formulation of the Composite Rating Indices</h3>
<div class="formula-box">
<strong>Batting Pressure Index (BPI):</strong><br>
BPI = 0.25&times;Z(SR<sub>HP</sub>) + 0.15&times;Z(Avg<sub>HP</sub>) + 0.20&times;Z(Value<sub>100</sub>) + 0.15&times;Z(&Delta;SR) + 0.05&times;Z(AvgRatio) + 0.10&times;Z(SuccessRate) + 0.10&times;Z(ln B<sub>HP</sub>)<br><br>
<strong>Bowling Pressure Index (BwPI):</strong><br>
BwPI = 0.25&times;Z(-Econ<sub>HP</sub>) + 0.15&times;Z(-SR<sub>HP</sub>) + 0.20&times;Z(Impact<sub>100</sub>) + 0.15&times;Z(&Delta;Econ) + 0.05&times;Z(&Delta;SR) + 0.10&times;Z(SuccessRate) + 0.10&times;Z(ln B<sub>HP</sub>)
</div>

<div class="page-break"></div>

<h2>4. Evidence and Deep Analysis for the Top-10 Selections</h2>

<div class="img-container">
    <img src="data:image/png;base64,{fig3_b64}" alt="Top Batters Scatter">
    <div class="caption">Figure 4: High-Pressure Strike Rate vs Batting Average for eligible batters. Bubble size represents HP balls faced; color gradient reflects &Delta; SR elevation.</div>
</div>

<h3>4.1 Analytical Breakdown of Top 10 Batters</h3>
<ol>
    <li><strong>Suryakumar Yadav (Rank 1 | BPI 100.0):</strong> The undisputed standard of T20 pressure batting. Faces 315 HP balls with an astonishing <strong>194.92 SR</strong> and <strong>38.38 Average</strong>, elevating his scoring rate by <strong>+37.88 rpo</strong> above his baseline. Produces +46.2 runs per 100 balls above match expectation.</li>
    <li><strong>Harry Tector (Rank 2 | BPI 99.22):</strong> The premier international collapse arrestor. Across 151 HP balls against India, Pakistan, England, and South Africa, Tector strikes at <strong>174.83</strong> while averaging <strong>52.80</strong> (&Delta; SR = <strong>+68.46</strong>), boasting an unmatched dot-ball avoidance of just 18.5%.</li>
    <li><strong>Naman Dhir (Rank 3 | BPI 91.50):</strong> The emerging phenom. In 167 HP deliveries, Dhir boasts a <strong>190.42 SR</strong>, 35.33 average, and a 52.9% match success rate with an elevation of +35.83.</li>
    <li><strong>Rajat Patidar (Rank 4 | BPI 75.95):</strong> Middle-overs spin demolisher. 185.38 HP strike rate, elevating by +32.19 over baseline, with 26.3% boundary percentage.</li>
    <li><strong>Shashank Singh (Rank 5 | BPI 75.43):</strong> Statistical outlier in wicket preservation. Across 229 HP balls, dismissed only 5 times (Average: <strong>75.00</strong>, Strike Rate: <strong>163.76</strong>). The premier lower-order chase closer of IPL 2024–2026.</li>
    <li><strong>Shreyas Iyer (Rank 6 | BPI 72.07):</strong> Crisis captain. Boasts the highest individual match success rate among all batters at <strong>64.3%</strong> across 28 pressurized innings (169.81 SR, 24.90 Avg).</li>
    <li><strong>Heinrich Klaasen (Rank 7 | BPI 71.19):</strong> The ultimate power-hitting benchmark against spin and pace at the death. 490 HP balls, 826 runs, 168.57 SR, 31.77 Avg, and 51.4% success rate.</li>
    <li><strong>Romario Shepherd (Rank 8 | BPI 70.63):</strong> Lethal death-over finisher. 387 HP balls, 162.02 SR, 33.00 Avg, with a massive +34.96 elevation over baseline.</li>
    <li><strong>Tim David (Rank 9 | BPI 70.37):</strong> Immense volume closer. Faced 644 HP balls (most in dataset after Hardik), tallying 1,080 runs at 167.70 SR and 34.84 average.</li>
    <li><strong>Namboori Tilak Varma (Rank 10 | BPI 69.91):</strong> Complete pressure accumulator and finisher. 637 HP balls, 1,004 runs, 157.61 SR, 34.62 Avg, elevating by +27.62 under stress.</li>
</ol>

<div class="img-container">
    <img src="data:image/png;base64,{fig4_b64}" alt="Top Bowlers Scatter">
    <div class="caption">Figure 5: High-Pressure Economy Rate vs Bowling Strike Rate for eligible bowlers. Inverted axes ensure the top-left quadrant represents elite performance (sub-7.5 economy and lethal strike rates).</div>
</div>

<h3>4.2 Analytical Breakdown of Top 10 Bowlers</h3>
<ol>
    <li><strong>Kuldeep Yadav (Rank 1 | BwPI 100.0):</strong> The premier pressure bowler across world cricket. Across 392 HP balls, takes <strong>37 wickets</strong> at an economy of <strong>7.01</strong> and a strike rate of <strong>10.59 balls/wicket</strong> (Average: 12.38). Incredibly, he is <strong>1.26 runs per over tighter</strong> under high pressure than in baseline overs. Total impact: +347.1 runs prevented.</li>
    <li><strong>Wanindu Hasaranga (Rank 2 | BwPI 95.56):</strong> 302 HP balls, 29 wickets, 7.25 economy, 10.41 strike rate, with an extraordinary <strong>80.6% over success rate</strong>.</li>
    <li><strong>Abrar Ahmed (Rank 3 | BwPI 95.09):</strong> Mystery spin strangulation. Concedes an astonishing <strong>6.07 rpo</strong> across 179 HP balls while taking 15 wickets (SR: 11.93, Dot%: 43.6%).</li>
    <li><strong>Sunil Narine (Rank 4 | BwPI 93.05):</strong> The impenetrable lock. 268 HP balls, 6.29 economy, 15.76 SR, and the highest over success rate among all bowlers at <strong>83.3%</strong>. Boundary conceded rate: only 10.1%.</li>
    <li><strong>Varun Chakravarthy (Rank 5 | BwPI 89.43):</strong> 408 HP balls, 25 wickets, <strong>6.84 economy</strong> (&Delta; Econ: <strong>+1.45</strong>), 16.32 SR, 79.5% success rate. The most economical frontline Indian spinner under pressure.</li>
    <li><strong>Shaheen Afridi (Rank 6 | BwPI 87.38):</strong> Extreme frontline strike weapon. 174 HP balls, 20 wickets, 7.66 economy, and an unmatched <strong>8.70 balls per wicket</strong> strike rate.</li>
    <li><strong>Noor Ahmad (Rank 7 | BwPI 84.59):</strong> 233 HP balls, 17 wickets, 7.31 economy, 13.71 SR, +0.83 &Delta; Econ, 79.5% over success rate.</li>
    <li><strong>Haris Rauf (Rank 8 | BwPI 82.99):</strong> High-speed death specialist. 250 HP balls, 26 wickets, 8.26 economy, 9.62 SR, 80.9% over success rate.</li>
    <li><strong>Mitchell Starc (Rank 9 | BwPI 79.77):</strong> Knockout assassin. Boasts the lowest bowling strike rate in cricket under pressure: <strong>7.64 balls per wicket</strong> across 168 balls (22 wickets, Avg: 12.09).</li>
    <li><strong>Axar Patel (Rank 10 | BwPI 78.36):</strong> Defensive masterclass. 407 HP balls, 20 wickets, <strong>7.06 economy</strong> (&Delta; Econ: +0.98), 76.6% over success rate.</li>
</ol>

<div class="page-break"></div>

<h2>5. Fair Comparisons, Sample Sizes & Competition Context</h2>
<h3>5.1 Sample Size Cutoff and Statistical Power</h3>
<p>To avoid "small sample bias" (e.g., a tail-ender hitting two sixes off 3 balls), we instituted a strict eligibility threshold: <strong>minimum 150 balls faced</strong> in High Pressure for batters, and <strong>minimum 150 legal balls bowled</strong> for bowlers. This represents roughly 25 full overs of acute pressure across the 2022–2026 window. Across the dataset, 78 batters and 80 bowlers met this threshold.</p>

<h3>5.2 Normalizing IPL vs T20I Formats</h3>
<p>Our exploratory analysis revealed that IPL matches exhibit higher baseline scoring rates (Mean SR: 139.46, Dismissal rate: 5.13%) compared to T20Is (Mean SR: 129.34, Dismissal rate: 5.67%), driven by flatter Indian pitches and the Impact Player substitution rule. Rather than using crude flat averages, our contextual Added Value metrics (<em>Batting Runs Added</em> and <em>Bowling Runs Prevented</em>) compute expected delivery outputs conditional on <code>[match_format, overid]</code>. This ensures an IPL death over is benchmarked against IPL death standards, while an international World Cup over is evaluated against T20I standards.</p>

<h2>6. Reliability, Consistency & Model Limitations</h2>
<h3>6.1 Cross-Match Consistency Testing</h3>
<p>To ensure players are not carried by a single outlier match, our model tracks over-by-over and innings-by-innings outcomes:
<ul>
    <li>Batting consistency requires producing positive impact across multiple tournaments and chasing scenarios. Top finishers like Suryakumar Yadav (50.0%), Heinrich Klaasen (51.4%), Shreyas Iyer (64.3%), and Andre Russell (59.4%) exhibit remarkably consistent success rates.</li>
    <li>Bowling consistency requires maintaining an economy &le; 8.5 rpo or capturing wickets in over 70% of pressurized overs bowled. Sunil Narine (83.3%), Wanindu Hasaranga (80.6%), Haris Rauf (80.9%), and Varun Chakravarthy (79.5%) demonstrate elite reliability.</li>
</ul>
</p>

<h3>6.2 Model Limitations and Boundary Cases</h3>
<ol>
    <li><em>Pitch and Venue Variance:</em> While the model adjusts for format and phase, extreme pitch conditions (e.g., Nassau County low-scoring tracks vs Eden Gardens 250+ shootouts) introduce localized noise. Future iterations could integrate venue park factors.</li>
    <li><em>Non-Striker Influence:</em> In chases, the batter on strike is occasionally constrained by a struggling partner at the other end.</li>
    <li><em>Fielding Restrictions and Dropped Catches:</em> Delivery records reflect official outcome; dropped catches at the death benefit the batter's average without being captured as a bowler error.</li>
</ol>

<hr>
<p style="text-align: center; color: #64748b; font-size: 9pt;">
    <em>SupeRR Selector Season 2 &bull; Round 1 Challenge &bull; Generated from 200,999 Deliveries (2022–2026)</em>
</p>

</body>
</html>
"""

html_path = 'd:/RR/SupeRR_Selector_Round1_Methodology_Report.html'
with open(html_path, 'w', encoding='utf-8') as f:
    f.write(html_content)
print("Saved HTML report.")

# Compile to PDF using Edge headless
pdf_path = 'd:/RR/SupeRR_Selector_Round1_Methodology_Report.pdf'
edge_path = r'C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe'
cmd = [edge_path, '--headless', '--disable-gpu', f'--print-to-pdf={pdf_path}', html_path]
res = subprocess.run(cmd, capture_output=True, text=True)
print("PDF compilation returncode:", res.returncode)
if os.path.exists(pdf_path):
    print(f"Successfully created PDF report: {pdf_path} (Size: {os.path.getsize(pdf_path)} bytes)")
else:
    print("PDF compilation failed.")

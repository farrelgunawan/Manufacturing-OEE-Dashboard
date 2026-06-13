import pandas as pd
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.gridspec import GridSpec
import os

df = pd.read_csv('data/manufacturing_data.csv')
df['date'] = pd.to_datetime(df['date'])
df['month'] = df['date'].dt.to_period('M').astype(str)
df['period'] = df['date'].apply(lambda x: 'After' if x >= pd.Timestamp('2024-10-01') else 'Before')

NAVY   = '#1F3864'
BLUE   = '#2E75B6'
GREEN  = '#70AD47'
ORANGE = '#ED7D31'
RED    = '#C00000'
GRAY   = '#595959'
LIGHT  = '#BDD7EE'
BG     = '#F5F7FA'
WHITE  = '#FFFFFF'

# Aggregations
monthly = df.groupby('month').agg(
    oee=('oee','mean'), availability=('availability','mean'),
    performance=('performance','mean'), quality=('quality','mean'),
    output=('output','sum'), good_units=('good_units','sum'),
    downtime=('downtime_min','mean'), defect_rate=('defect_rate','mean'),
).reset_index()

shift = df.groupby('shift').agg(
    oee=('oee','mean'), output=('output','sum'),
    defect_rate=('defect_rate','mean'), downtime=('downtime_min','mean'),
).reset_index()

line_df = df.groupby('line').agg(
    oee=('oee','mean'), defect_rate=('defect_rate','mean'),
    downtime=('downtime_min','mean'),
).reset_index()

causes = df[df['downtime_cause']!='None']['downtime_cause'].value_counts()
defects = df['defect_type'].value_counts()

before = df[df['period']=='Before']
after  = df[df['period']=='After']

months = monthly['month'].tolist()
xticks = range(len(months))
xtick_labels = [m[-5:] for m in months]  # MM format
intervention_idx = months.index('2024-10')

# ================================================================
fig = plt.figure(figsize=(24, 28), facecolor=BG)
fig.suptitle('Manufacturing OEE Analytics Dashboard\nPT. Prima Jaya Fenolik Melamin — Production Performance 2024',
             fontsize=18, fontweight='bold', color=NAVY, y=0.98)

gs = GridSpec(4, 3, figure=fig, hspace=0.45, wspace=0.35,
              left=0.06, right=0.97, top=0.94, bottom=0.04)

def style_ax(ax, title):
    ax.set_facecolor(WHITE)
    ax.set_title(title, fontsize=11, fontweight='bold', color=NAVY, pad=8)
    ax.tick_params(colors=GRAY, labelsize=8)
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)
    ax.spines['left'].set_color('#DDDDDD')
    ax.spines['bottom'].set_color('#DDDDDD')
    ax.yaxis.grid(True, color='#EEEEEE', linewidth=0.7)
    ax.set_axisbelow(True)

# ---- 1. Monthly OEE Trend ----------------------------------------
ax1 = fig.add_subplot(gs[0, 0])
style_ax(ax1, 'Monthly OEE Trend (%)')
oee_vals = (monthly['oee']*100).round(1).tolist()
ax1.plot(xticks, oee_vals, color=NAVY, linewidth=2.5, marker='o', markersize=5)
ax1.axhline(70, color=ORANGE, linewidth=1.5, linestyle='--', alpha=0.8, label='Target 70%')
ax1.axvspan(intervention_idx-0.5, len(months)-0.5, alpha=0.08, color=GREEN, label='Post-intervention')
ax1.set_xticks(xticks); ax1.set_xticklabels(xtick_labels, rotation=45)
ax1.set_ylabel('%', color=GRAY, fontsize=9)
ax1.legend(fontsize=7)

# ---- 2. OEE Components -------------------------------------------
ax2 = fig.add_subplot(gs[0, 1])
style_ax(ax2, 'OEE Components Over Time (%)')
ax2.plot(xticks, (monthly['availability']*100).round(1), color=BLUE, linewidth=2, label='Availability')
ax2.plot(xticks, (monthly['performance']*100).round(1), color=ORANGE, linewidth=2, label='Performance')
ax2.plot(xticks, (monthly['quality']*100).round(1), color=GREEN, linewidth=2, label='Quality')
ax2.set_xticks(xticks); ax2.set_xticklabels(xtick_labels, rotation=45)
ax2.set_ylabel('%', color=GRAY, fontsize=9)
ax2.legend(fontsize=7)

# ---- 3. Monthly Output -------------------------------------------
ax3 = fig.add_subplot(gs[0, 2])
style_ax(ax3, 'Total Production Output by Month')
bar_colors = [GREEN if m >= '2024-10' else BLUE for m in months]
bars = ax3.bar(xticks, monthly['output'], color=bar_colors, width=0.7, edgecolor='white')
ax3.set_xticks(xticks); ax3.set_xticklabels(xtick_labels, rotation=45)
ax3.set_ylabel('Units', color=GRAY, fontsize=9)
patch1 = mpatches.Patch(color=BLUE, label='Before Intervention')
patch2 = mpatches.Patch(color=GREEN, label='After Intervention')
ax3.legend(handles=[patch1, patch2], fontsize=7)

# ---- 4. Before vs After ------------------------------------------
ax4 = fig.add_subplot(gs[1, 0])
style_ax(ax4, 'Before vs After Intervention')
kpis = ['OEE (%)', 'Defect Rate (%)', 'Downtime (min)']
before_vals = [round(before['oee'].mean()*100,1), round(before['defect_rate'].mean()*100,1), round(before['downtime_min'].mean(),1)]
after_vals  = [round(after['oee'].mean()*100,1),  round(after['defect_rate'].mean()*100,1),  round(after['downtime_min'].mean(),1)]
x4 = np.arange(len(kpis))
w = 0.35
b1 = ax4.bar(x4-w/2, before_vals, w, color=BLUE, label='Before', edgecolor='white')
b2 = ax4.bar(x4+w/2, after_vals,  w, color=GREEN, label='After', edgecolor='white')
ax4.set_xticks(x4); ax4.set_xticklabels(kpis, fontsize=8)
ax4.legend(fontsize=7)
for bar in b1: ax4.text(bar.get_x()+bar.get_width()/2, bar.get_height()+0.3, f'{bar.get_height()}', ha='center', va='bottom', fontsize=7, color=GRAY)
for bar in b2: ax4.text(bar.get_x()+bar.get_width()/2, bar.get_height()+0.3, f'{bar.get_height()}', ha='center', va='bottom', fontsize=7, color=GRAY)

# ---- 5. Downtime Causes ------------------------------------------
ax5 = fig.add_subplot(gs[1, 1])
style_ax(ax5, 'Downtime by Root Cause')
ax5.barh(causes.index, causes.values, color=ORANGE, edgecolor='white', height=0.6)
ax5.set_xlabel('Count', color=GRAY, fontsize=9)
for i, v in enumerate(causes.values): ax5.text(v+5, i, str(v), va='center', fontsize=8, color=GRAY)

# ---- 6. Defect Type Pie ------------------------------------------
ax6 = fig.add_subplot(gs[1, 2])
ax6.set_facecolor(WHITE)
ax6.set_title('Defect Type Distribution', fontsize=11, fontweight='bold', color=NAVY, pad=8)
colors_pie = [NAVY, BLUE, LIGHT, ORANGE, GREEN]
wedges, texts, autotexts = ax6.pie(
    defects.values, labels=defects.index,
    colors=colors_pie, autopct='%1.1f%%',
    startangle=140, wedgeprops=dict(edgecolor='white', linewidth=1.5),
    textprops=dict(fontsize=8)
)
for at in autotexts: at.set_fontsize(7)

# ---- 7. OEE by Line ----------------------------------------------
ax7 = fig.add_subplot(gs[2, 0])
style_ax(ax7, 'OEE by Production Line (%)')
oee_line = (line_df['oee']*100).round(1)
bars7 = ax7.bar(line_df['line'], oee_line, color=[NAVY,BLUE,LIGHT,ORANGE,GREEN], edgecolor='white', width=0.6)
ax7.axhline(70, color=ORANGE, linewidth=1.5, linestyle='--', alpha=0.8)
ax7.set_ylabel('%', color=GRAY, fontsize=9)
for bar in bars7: ax7.text(bar.get_x()+bar.get_width()/2, bar.get_height()+0.2, f'{bar.get_height()}%', ha='center', va='bottom', fontsize=8, color=GRAY)

# ---- 8. Shift Comparison -----------------------------------------
ax8 = fig.add_subplot(gs[2, 1])
style_ax(ax8, 'Shift Performance Comparison')
cats = ['OEE (%)', 'Defect Rate (%)', 'Downtime (min)']
x8 = np.arange(len(cats))
for i, (_, row) in enumerate(shift.iterrows()):
    vals8 = [round(row['oee']*100,1), round(row['defect_rate']*100,1), round(row['downtime'],1)]
    ax8.bar(x8 + i*0.35 - 0.175, vals8, 0.35, label=row['shift'],
            color=NAVY if i==0 else BLUE, edgecolor='white')
ax8.set_xticks(x8); ax8.set_xticklabels(cats, fontsize=8)
ax8.legend(fontsize=7)

# ---- 9. Monthly Defect Rate --------------------------------------
ax9 = fig.add_subplot(gs[2, 2])
style_ax(ax9, 'Monthly Defect Rate Trend (%)')
ax9.plot(xticks, (monthly['defect_rate']*100).round(2), color=RED, linewidth=2.5, marker='o', markersize=5)
ax9.axvspan(intervention_idx-0.5, len(months)-0.5, alpha=0.08, color=GREEN)
ax9.set_xticks(xticks); ax9.set_xticklabels(xtick_labels, rotation=45)
ax9.set_ylabel('%', color=GRAY, fontsize=9)

# ---- 10. Downtime per Shift Trend --------------------------------
ax10 = fig.add_subplot(gs[3, 0])
style_ax(ax10, 'Avg Downtime per Shift by Month (min)')
monthly_shift = df.groupby(['month','shift'])['downtime_min'].mean().reset_index()
for s, color in [('Shift 1', NAVY), ('Shift 2', BLUE)]:
    sub = monthly_shift[monthly_shift['shift']==s]
    ax10.plot(range(len(sub)), sub['downtime_min'].round(1), color=color, linewidth=2, linestyle='--', label=s)
ax10.set_xticks(range(len(months))); ax10.set_xticklabels(xtick_labels, rotation=45)
ax10.set_ylabel('Minutes', color=GRAY, fontsize=9)
ax10.legend(fontsize=7)

# ---- 11. Availability vs Performance Scatter ---------------------
ax11 = fig.add_subplot(gs[3, 1])
style_ax(ax11, 'Availability vs Performance (colored by Quality)')
sample = df.sample(500, random_state=42)
sc = ax11.scatter(
    sample['availability']*100, sample['performance']*100,
    c=sample['quality']*100, cmap='Blues', alpha=0.5, s=15,
    vmin=75, vmax=100
)
ax11.set_xlabel('Availability (%)', color=GRAY, fontsize=9)
ax11.set_ylabel('Performance (%)', color=GRAY, fontsize=9)
cbar = plt.colorbar(sc, ax=ax11)
cbar.set_label('Quality (%)', fontsize=8)
cbar.ax.tick_params(labelsize=7)

# ---- 12. Good Units vs Total Output ------------------------------
ax12 = fig.add_subplot(gs[3, 2])
style_ax(ax12, 'Good Units vs Total Output by Month')
ax12.bar(xticks, monthly['output'],    color=LIGHT,  label='Total Output', edgecolor='white', width=0.7)
ax12.bar(xticks, monthly['good_units'], color=GREEN, label='Good Units',   edgecolor='white', width=0.7)
ax12.set_xticks(xticks); ax12.set_xticklabels(xtick_labels, rotation=45)
ax12.set_ylabel('Units', color=GRAY, fontsize=9)
ax12.legend(fontsize=7)

os.makedirs('output', exist_ok=True)
plt.savefig('output/dashboard_preview.png', dpi=150, bbox_inches='tight', facecolor=BG)
print('Dashboard saved: output/dashboard_preview.png')

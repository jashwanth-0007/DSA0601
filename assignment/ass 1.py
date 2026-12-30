
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.colors as mcolors
import matplotlib.ticker as mticker
import seaborn as sns
import math
import os

# ============================================================
# DSA0601 - DATA HANDLING AND VISUALIZATION
# ASSIGNMENT 1 - CO1 (PYTHON)
# Name: Jashwanth.G.R
# Register No: 192524384
# ============================================================

os.makedirs("DSA0601_Charts", exist_ok=True)

sns.set_theme(style="whitegrid", font_scale=0.9)

# ============================================================
# DATA
# ============================================================

markets = [f"M{i}" for i in range(1, 11)]

crop_groups = [
    "Vegetables", "Fruits", "Cereals", "Pulses",
    "Spices", "Flowers", "Vegetables", "Spices",
    "Fruits", "Cereals"
]

arrivals = np.array([
    52000, 18500, 7400, 2600, 950,
    410, 120, 45, 3200, 0
])

prices = np.array([
    1850, 3400, 2300, 6800, 12500,
    9600, 2100, 15800, 4100, 2250
])

grades = ["B", "A", "A", "B", "A",
          "C", "C", "B", "B", "C"]

# Table 4
tomato_2024 = np.array([22, 35, 18, 41, 27, 15, 30, 24])
tomato_2025 = np.array([28, 31, 26, 44, 25, 21, 39, 24])

# Table 5
months = [
    "Jan", "Feb", "Mar", "Apr", "May", "Jun",
    "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"
]

onion_prices = np.array([
    34, 30, 26, 22, 21, 24,
    29, 38, 52, 68, 61, 45
])

# Table 6
rainfall = np.array([
    25, 10, 15, 40, 60, 50,
    70, 110, 120, 280, 350, 140
])

# Table 7
directions = ["N", "NE", "E", "SE", "S", "SW", "W", "NW"]
wind_percentage = np.array([8, 22, 18, 9, 6, 12, 15, 10])

# Table 9
districts = [
    "Chennai", "Coimbatore", "Madurai", "Salem",
    "Tiruchirappalli", "Tirunelveli", "Vellore",
    "Erode", "Thanjavur", "Dindigul"
]

price_change = np.array([
    12.4, -6.8, 3.1, -18.0, 7.5,
    -2.2, 25.0, -11.6, 0.4, 16.9
])

# ============================================================
# TASK 1 - FRAME THE QUESTIONS AND SELECT TECHNIQUES
# ============================================================

print("\nTASK 1 - DATA VISUALIZATION REQUIREMENTS")

requirements = pd.DataFrame({
    "Audience": [
        "Farmers",
        "Traders",
        "District Officers",
        "Board",
        "Market Visitors"
    ],
    "Requirement": [
        "Understand arrivals and prices",
        "Compare market prices",
        "Monitor district changes",
        "Identify markets needing attention",
        "Read printed reports"
    ]
})

print(requirements.to_string(index=False))

decision_table = pd.DataFrame({
    "Data Type": [
        "Nominal",
        "Ordinal",
        "Continuous",
        "Positive and Negative",
        "Cyclic"
    ],
    "Recommended Technique": [
        "Qualitative colour scale",
        "Shape and ordered scale",
        "Position and length",
        "Diverging colour scale",
        "Polar coordinates"
    ]
})

print("\nDecision Table")
print(decision_table.to_string(index=False))

# ============================================================
# TASK 2 - CLASSIFY DATA AND MAP AESTHETICS
# ============================================================

print("\nTASK 2 - DATA CLASSIFICATION")

variables = pd.DataFrame({
    "Variable": [
        "Market", "District", "Crop Group", "Quality Grade",
        "Month", "Date of Record", "Arrivals", "Modal Price",
        "Price Change", "Organic Certified", "Market Rank",
        "Temperature", "Wind Direction", "Officer Remark"
    ],
    "Data Type": [
        "Nominal", "Nominal", "Nominal", "Ordinal",
        "Date/Time", "Date/Time", "Continuous", "Continuous",
        "Continuous", "Nominal", "Ordinal", "Continuous",
        "Cyclic Quantitative", "Text"
    ]
})

print(variables.to_string(index=False))

# Five-variable chart

crop_colors = {
    "Vegetables": "#0072B2",
    "Fruits": "#E69F00",
    "Cereals": "#009E73",
    "Pulses": "#56B4E9",
    "Spices": "#CC79A7",
    "Flowers": "#D55E00"
}

grade_markers = {
    "A": "o",
    "B": "s",
    "C": "^"
}

plt.figure(figsize=(10, 6))

for i in range(len(markets)):

    x_value = arrivals[i] if arrivals[i] > 0 else 1

    plt.scatter(
        x_value,
        prices[i],
        s=80,
        color=crop_colors[crop_groups[i]],
        marker=grade_markers[grades[i]],
        edgecolor="black",
        label=crop_groups[i] if crop_groups[i] not in
        [crop_groups[j] for j in range(i)] else None
    )

    plt.annotate(markets[i], (x_value, prices[i]))

plt.xscale("log")
plt.xlabel("Arrivals (Tonnes - Log Scale)")
plt.ylabel("Modal Price (Rs/Quintal)")
plt.title("Market Arrivals and Modal Prices")
plt.legend()
plt.tight_layout()
plt.savefig("DSA0601_Charts/task2_market_chart.png")
plt.show()

# ============================================================
# TASK 3 - BUILD THE SCALES
# ============================================================

print("\nTASK 3 - SCALE CALCULATIONS")

# Linear position scale

axis_length = 15
maximum_price = 16000

for market, value in zip(["M1", "M5", "M8"],
                         [1850, 12500, 15800]):

    position = axis_length * value / maximum_price

    print(market, "Position =", round(position, 3), "cm")

price_at_9cm = maximum_price * 9 / axis_length

print("Price at 9 cm =", price_at_9cm)

# Area proportional point size

maximum_arrivals = 52000
maximum_radius = 1.0

print("\nArea Proportional Radius")

for market, value in zip(["M4", "M5", "M7"],
                         [2600, 950, 120]):

    radius = maximum_radius * math.sqrt(
        value / maximum_arrivals
    )

    print(market, "Radius =", round(radius, 4), "cm")

# Incorrect radius proportional calculation

incorrect_radius = 1.0 * 2600 / 52000

correct_radius = math.sqrt(2600 / 52000)

area_ratio = (incorrect_radius / correct_radius) ** 2

print("Incorrect M4 Radius =", incorrect_radius)
print("Correct M4 Radius =", correct_radius)
print("Displayed area fraction =", area_ratio)
print("Times too small by area =", 1 / area_ratio)

# Scale dictionaries

print("\nGrade Marker Scale")
print(grade_markers)

print("\nCrop Colour Scale")
print(crop_colors)

# Scatter size mapping
# Matplotlib s represents marker area in points squared.

sizes = 1000 * np.sqrt(arrivals / maximum_arrivals)
sizes[arrivals == 0] = 20

plt.figure(figsize=(9, 5))

plt.scatter(
    prices,
    arrivals,
    s=sizes,
    color="steelblue",
    edgecolor="black"
)

plt.xlabel("Modal Price (Rs/Quintal)")
plt.ylabel("Arrivals (Tonnes)")
plt.title("Price and Arrival Scale Mapping")
plt.tight_layout()
plt.savefig("DSA0601_Charts/task3_scale_chart.png")
plt.show()

# ============================================================
# TASK 4 - CARTESIAN COORDINATES AND ASPECT RATIO
# ============================================================

print("\nTASK 4 - CARTESIAN COORDINATES")

# Panel size calculation

panel_width = (50 - 10) * 0.2
panel_height = (50 - 10) * 0.2

print("Panel Width =", panel_width, "cm")
print("Panel Height =", panel_height, "cm")

# Tomato price comparison

percentage_change = (
    (tomato_2025 - tomato_2024) / tomato_2024
) * 100

comparison = pd.DataFrame({
    "Market": [f"K{i}" for i in range(1, 9)],
    "2024": tomato_2024,
    "2025": tomato_2025,
    "Change (%)": percentage_change
})

print(comparison.to_string(index=False))

above = np.sum(tomato_2025 > tomato_2024)
below = np.sum(tomato_2025 < tomato_2024)
equal = np.sum(tomato_2025 == tomato_2024)

print("Above y=x:", above)
print("Below y=x:", below)
print("On y=x:", equal)

plt.figure(figsize=(7, 7))

plt.scatter(tomato_2024, tomato_2025, s=80)

for i in range(8):
    plt.annotate(
        f"K{i+1}",
        (tomato_2024[i], tomato_2025[i])
    )

plt.plot([10, 50], [10, 50], "r--", label="y = x")

plt.xlim(10, 50)
plt.ylim(10, 50)
plt.gca().set_aspect("equal")

plt.xlabel("2024 Price (Rs/kg)")
plt.ylabel("2025 Price (Rs/kg)")
plt.title("Tomato Price Comparison")
plt.legend()

plt.tight_layout()
plt.savefig("DSA0601_Charts/task4_tomato_comparison.png")
plt.show()

# Onion price slope calculation

dx = 1

rising_change = 52 - 38
falling_change = 22 - 26

angle_rise_4cm = math.degrees(
    math.atan((rising_change * 4 / 60) / dx)
)

angle_fall_4cm = math.degrees(
    math.atan((abs(falling_change) * 4 / 60) / dx)
)

angle_rise_12cm = math.degrees(
    math.atan((rising_change * 12 / 60) / dx)
)

angle_fall_12cm = math.degrees(
    math.atan((abs(falling_change) * 12 / 60) / dx)
)

print("\nSlope Angles")

print("Rise at 4 cm =", angle_rise_4cm)
print("Fall at 4 cm =", angle_fall_4cm)
print("Rise at 12 cm =", angle_rise_12cm)
print("Fall at 12 cm =", angle_fall_12cm)

# Onion price chart

plt.figure(figsize=(10, 4))

plt.plot(
    months,
    onion_prices,
    marker="o",
    linewidth=2
)

plt.xlabel("Month")
plt.ylabel("Price (Rs/kg)")
plt.title("Monthly Onion Prices - 2025")

plt.tight_layout()
plt.savefig("DSA0601_Charts/task4_onion_price.png")
plt.show()

# ============================================================
# TASK 5 - NONLINEAR AXES
# ============================================================

print("\nTASK 5 - NONLINEAR AXES")

positive_arrivals = arrivals[arrivals > 0]
positive_markets = np.array(markets)[arrivals > 0]

log_values = np.log10(positive_arrivals)

log_positions = (
    12 * (log_values - 1) / 4
)

linear_positions = (
    12 * positive_arrivals / 52000
)

sqrt_positions = (
    12 * np.sqrt(positive_arrivals / 52000)
)

log_table = pd.DataFrame({
    "Market": positive_markets,
    "Arrivals": positive_arrivals,
    "Log10": log_values,
    "Log Position": log_positions,
    "Linear Position": linear_positions,
    "Square Root Position": sqrt_positions
})

print(log_table.round(3).to_string(index=False))

print("\nMarkets in First 1 cm")

print(
    "Log Axis:",
    np.sum(log_positions < 1)
)

print(
    "Linear Axis:",
    np.sum(linear_positions < 1)
)

print(
    "Square Root Axis:",
    np.sum(sqrt_positions < 1)
)

# Equal ratio demonstration

values = np.array([120, 1200, 12000])

print("\nEqual Ratio Demonstration")

print(np.log10(values))

print("120 to 1200 ratio =", 1200 / 120)
print("1200 to 12000 ratio =", 12000 / 1200)

# Logarithmic chart

plt.figure(figsize=(9, 5))

plt.scatter(
    positive_arrivals,
    positive_markets,
    color="blue",
    s=80
)

plt.xscale("log")

plt.xticks(
    [10, 100, 1000, 10000, 100000],
    ["10", "100", "1,000", "10,000", "100,000"]
)

plt.xlabel("Arrivals (Tonnes)")
plt.ylabel("Market")
plt.title("Market Arrivals - Logarithmic Scale")

plt.annotate(
    "M10 = 0 tonnes (not plotted on log axis)",
    xy=(0.02, 0.03),
    xycoords="axes fraction"
)

plt.tight_layout()
plt.savefig("DSA0601_Charts/task5_log_axis.png")
plt.show()

# ============================================================
# TASK 6 - POLAR COORDINATES
# ============================================================

print("\nTASK 6 - POLAR COORDINATES")

theta = (
    np.arange(12) + 0.5
) * 2 * np.pi / 12

# October is index 9

october_angle = 285
october_radius = 6 * 280 / 350

theta_october = math.radians(october_angle)

x_october = october_radius * math.sin(theta_october)
y_october = october_radius * math.cos(theta_october)

print("October Angle =", october_angle)
print("October Radius =", october_radius)
print("October X =", x_october)
print("October Y =", y_october)

# Rainfall wedge area comparison

rainfall_ratio = 350 / 110
area_ratio = rainfall_ratio ** 2

print("Rainfall Ratio =", rainfall_ratio)
print("Wedge Area Ratio =", area_ratio)

# Square-root radius rainfall chart

radius = 6 * np.sqrt(rainfall / 350)

plt.figure(figsize=(8, 8))

ax = plt.subplot(111, projection="polar")

ax.set_theta_zero_location("N")
ax.set_theta_direction(-1)

ax.bar(
    theta,
    radius,
    width=2 * np.pi / 12 * 0.85,
    color="skyblue",
    edgecolor="black"
)

ax.set_xticks(theta)
ax.set_xticklabels(months)

plt.title("Monthly Rainfall - Polar Bar Chart")

plt.tight_layout()
plt.savefig("DSA0601_Charts/task6_rainfall_polar.png")
plt.show()

# Wind rose

wind_theta = np.arange(8) * 2 * np.pi / 8

plt.figure(figsize=(8, 8))

ax = plt.subplot(111, projection="polar")

ax.set_theta_zero_location("N")
ax.set_theta_direction(-1)

ax.bar(
    wind_theta,
    wind_percentage,
    width=np.pi / 4 * 0.85,
    color="orange",
    edgecolor="black"
)

ax.set_xticks(wind_theta)
ax.set_xticklabels(directions)

plt.title("Wind Rose")

plt.tight_layout()
plt.savefig("DSA0601_Charts/task6_wind_rose.png")
plt.show()

print(
    "Prevailing Wind Direction:",
    directions[np.argmax(wind_percentage)]
)

print(
    "N + NE + E Share:",
    wind_percentage[0] +
    wind_percentage[1] +
    wind_percentage[2],
    "%"
)

# ============================================================
# TASK 7 - COLOUR AS A TOOL TO DISTINGUISH
# ============================================================

print("\nTASK 7 - COLOUR DISTINGUISHING")

original_palette = {
    "Vegetables": "#E41A1C",
    "Fruits": "#4DAF4A",
    "Pulses": "#377EB8",
    "Cereals": "#FF7F00",
    "Spices": "#984EA3",
    "Flowers": "#FFFF33"
}

def relative_luminance(hex_color):

    rgb = mcolors.to_rgb(hex_color)

    rgb_linear = []

    for value in rgb:

        if value <= 0.04045:
            rgb_linear.append(value / 12.92)

        else:
            rgb_linear.append(
                ((value + 0.055) / 1.055) ** 2.4
            )

    r, g, b = rgb_linear

    return (
        0.2126 * r +
        0.7152 * g +
        0.0722 * b
    )


def contrast_ratio(color1, color2):

    l1 = relative_luminance(color1)
    l2 = relative_luminance(color2)

    lighter = max(l1, l2)
    darker = min(l1, l2)

    return (lighter + 0.05) / (darker + 0.05)


print("\nOriginal Palette Contrast")

for name, colour in original_palette.items():

    luminance = relative_luminance(colour)

    contrast = contrast_ratio(colour, "#FFFFFF")

    print(
        name,
        "Luminance =", round(luminance, 3),
        "Contrast =", round(contrast, 2)
    )

# Simulated deuteranopia colours from Table 8

deuteranopia = {
    "Vegetables": "#938208",
    "Fruits": "#A69852",
    "Pulses": "#5274B7",
    "Cereals": "#C4AE00",
    "Spices": "#586EA1",
    "Flowers": "#FFFA47"
}

print("\nDeuteranopia Contrast")

print(
    "Vegetables vs Fruits:",
    round(
        contrast_ratio(
            deuteranopia["Vegetables"],
            deuteranopia["Fruits"]
        ), 2
    )
)

print(
    "Vegetables vs Cereals:",
    round(
        contrast_ratio(
            deuteranopia["Vegetables"],
            deuteranopia["Cereals"]
        ), 2
    )
)

# Revised colour palette

revised_palette = {
    "Vegetables": "#0072B2",
    "Fruits": "#E69F00",
    "Pulses": "#009E73",
    "Cereals": "#56B4E9",
    "Spices": "#CC79A7",
    "Flowers": "#D55E00"
}

print("\nRevised Palette")

for name, colour in revised_palette.items():

    print(
        name,
        colour,
        "Contrast:",
        round(contrast_ratio(colour, "#FFFFFF"), 2)
    )

# Palette display

plt.figure(figsize=(10, 3))

for i, (name, colour) in enumerate(revised_palette.items()):

    plt.bar(
        i,
        1,
        color=colour,
        edgecolor="black"
    )

plt.xticks(
    range(6),
    revised_palette.keys(),
    rotation=30
)

plt.yticks([])
plt.title("Colour Blind Friendly Qualitative Palette")

plt.tight_layout()
plt.savefig("DSA0601_Charts/task7_revised_palette.png")
plt.show()

# ============================================================
# TASK 8 - COLOUR TO REPRESENT DATA VALUES
# ============================================================

print("\nTASK 8 - PRICE CHANGE COLOUR SCALE")

# Diverging normalization

normalized = (price_change + 25) / 50

district_table = pd.DataFrame({
    "District": districts,
    "Change": price_change,
    "Normalized Position": normalized
})

print(district_table.round(3).to_string(index=False))

# Five classes

breaks = [-25, -15, -5, 5, 15, 25]

class_counts = []

for i in range(len(breaks) - 1):

    if i == len(breaks) - 2:

        count = np.sum(
            (price_change >= breaks[i]) &
            (price_change <= breaks[i + 1])
        )

    else:

        count = np.sum(
            (price_change >= breaks[i]) &
            (price_change < breaks[i + 1])
        )

    class_counts.append(count)

print("\nClass Counts")

for i, count in enumerate(class_counts):

    print(
        breaks[i],
        "to",
        breaks[i + 1],
        "=",
        count
    )

# Diverging colour chart

norm = mcolors.TwoSlopeNorm(
    vmin=-25,
    vcenter=0,
    vmax=25
)

plt.figure(figsize=(10, 6))

plt.barh(
    districts,
    price_change,
    color=plt.cm.RdBu_r(norm(price_change)),
    edgecolor="black"
)

plt.axvline(
    0,
    color="black",
    linewidth=1
)

plt.xlabel("Price Change (%)")
plt.ylabel("District")
plt.title("District-wise Modal Price Change")

plt.tight_layout()
plt.savefig("DSA0601_Charts/task8_diverging_colour.png")
plt.show()

# Sequential arrivals scale

positive_mask = arrivals > 0

log_arrivals = np.zeros(len(arrivals))

log_arrivals[positive_mask] = np.log10(
    arrivals[positive_mask]
)

plt.figure(figsize=(9, 5))

plt.scatter(
    markets,
    arrivals,
    c=log_arrivals,
    cmap="viridis",
    s=100,
    edgecolor="black"
)

plt.colorbar(label="Log10(Arrivals)")

plt.xlabel("Market")
plt.ylabel("Arrivals (Tonnes)")
plt.title("Arrivals with Sequential Colour Scale")

plt.tight_layout()
plt.savefig("DSA0601_Charts/task8_sequential_colour.png")
plt.show()

# ============================================================
# TASK 9 - COLOUR AS A TOOL TO HIGHLIGHT
# ============================================================

print("\nTASK 9 - HIGHLIGHTING MARKET")

highlight_colour = "#D55E00"
context_colour = "#BBBBBB"
text_colour = "#333333"

print(
    "Highlight Contrast:",
    contrast_ratio(highlight_colour, "#FFFFFF")
)

print(
    "Context Contrast:",
    contrast_ratio(context_colour, "#FFFFFF")
)

print(
    "Text Contrast:",
    contrast_ratio(text_colour, "#FFFFFF")
)

print(
    "Highlight vs Context:",
    contrast_ratio(highlight_colour, context_colour)
)

# Grayscale calculation

def grayscale_value(hex_colour):

    rgb = mcolors.to_rgb(hex_colour)

    r, g, b = [value * 255 for value in rgb]

    return (
        0.299 * r +
        0.587 * g +
        0.114 * b
    )


print(
    "Highlight Grayscale:",
    grayscale_value(highlight_colour)
)

print(
    "Context Grayscale:",
    grayscale_value(context_colour)
)

# Highlight M5

bar_colours = [
    highlight_colour if market == "M5"
    else context_colour
    for market in markets
]

plt.figure(figsize=(10, 5))

bars = plt.bar(
    markets,
    prices,
    color=bar_colours,
    edgecolor="black"
)

plt.bar_label(
    bars,
    fmt="%.0f",
    padding=3
)

plt.xlabel("Market")
plt.ylabel("Modal Price (Rs/Quintal)")
plt.title("Modal Price - M5 Highlighted")

plt.tight_layout()
plt.savefig("DSA0601_Charts/task9_highlight.png")
plt.show()

# ============================================================
# TASK 10 - TEST EFFECTIVE COLOUR PALETTES
# ============================================================

print("\nTASK 10 - PALETTE TESTING")

palettes = {

    "P1 Viridis": [
        "#440154",
        "#3B528B",
        "#21908C",
        "#5DC863",
        "#FDE725"
    ],

    "P2 Rainbow": [
        "#FF0000",
        "#FFFF00",
        "#00FF00",
        "#00FFFF",
        "#0000FF"
    ],

    "P3 Blues": [
        "#EFF3FF",
        "#BDD7E7",
        "#6BAED6",
        "#3182BD",
        "#08519C"
    ]
}


def calculate_grayscale(hex_colour):

    rgb = mcolors.to_rgb(hex_colour)

    r, g, b = [value * 255 for value in rgb]

    return (
        0.299 * r +
        0.587 * g +
        0.114 * b
    )


for palette_name, colours in palettes.items():

    print("\n", palette_name)

    luminance_values = []
    grayscale_values = []

    for colour in colours:

        luminance = relative_luminance(colour)
        grayscale = calculate_grayscale(colour)

        luminance_values.append(luminance)
        grayscale_values.append(grayscale)

        print(
            colour,
            "Luminance:",
            round(luminance, 3),
            "Grayscale:",
            round(grayscale, 2)
        )

    print(
        "Monotonic Luminance:",
        all(
            luminance_values[i] <= luminance_values[i + 1]
            for i in range(len(luminance_values) - 1)
        )
        or
        all(
            luminance_values[i] >= luminance_values[i + 1]
            for i in range(len(luminance_values) - 1)
        )
    )

# Display palettes

fig, axes = plt.subplots(3, 1, figsize=(10, 5))

for ax, (name, colours) in zip(axes, palettes.items()):

    for i, colour in enumerate(colours):

        ax.bar(
            i,
            1,
            color=colour,
            edgecolor="black"
        )

    ax.set_title(name)
    ax.set_yticks([])
    ax.set_xticks(range(5))

plt.tight_layout()
plt.savefig("DSA0601_Charts/task10_palette_comparison.png")
plt.show()

# Optional colour-vision simulation

try:

    from colorspacious import cspace_convert

    rgb = np.array([
        mcolors.to_rgb(c)
        for c in palettes["P1 Viridis"]
    ])

    simulated = cspace_convert(
        rgb,
        "sRGB1",
        {
            "name": "sRGB1+CVD",
            "cvd_type": "deuteranomaly",
            "severity": 100
        }
    )

    simulated = np.clip(simulated, 0, 1)

    fig, axes = plt.subplots(2, 1, figsize=(10, 4))

    for ax, colours, title in [
        (axes[0], rgb, "Original Viridis"),
        (axes[1], simulated, "Deuteranomaly Simulation")
    ]:

        for i, colour in enumerate(colours):

            ax.bar(i, 1, color=colour)

        ax.set_title(title)
        ax.set_yticks([])

    plt.tight_layout()
    plt.savefig("DSA0601_Charts/task10_cvd_simulation.png")
    plt.show()

except ImportError:

    print(
        "Install colorspacious for colour vision simulation:"
    )

    print("pip install colorspacious")

# ============================================================
# TASK 11 - INTEGRATE, REVISE AND DEFEND THE BULLETIN
# ============================================================

print("\nTASK 11 - INTEGRATED BULLETIN")

# Reusable Matplotlib style

STYLE = {

    "figure.dpi": 140,
    "savefig.dpi": 180,
    "font.family": "DejaVu Sans",
    "font.size": 9,
    "axes.labelsize": 9,
    "axes.titlesize": 11,
    "axes.edgecolor": "#333333",
    "text.color": "#333333",
    "axes.labelcolor": "#333333",
    "axes.grid": True,
    "grid.alpha": 0.20,
    "legend.frameon": False
}


def crop_palette():

    return {

        "Vegetables": "#0072B2",
        "Fruits": "#E69F00",
        "Pulses": "#009E73",
        "Cereals": "#56B4E9",
        "Spices": "#CC79A7",
        "Flowers": "#D55E00"

    }


# New requirement: 30 districts

district_height = 12 / 30

print(
    "Available height per district:",
    district_height,
    "cm"
)

print(
    "Number of reliably distinguishable original categories:",
    len(crop_palette())
)

# Sorted district dot plot

sorted_indices = np.argsort(price_change)

sorted_districts = np.array(districts)[sorted_indices]

sorted_changes = price_change[sorted_indices]

plt.figure(figsize=(9, 6))

plt.scatter(
    sorted_changes,
    sorted_districts,
    color="#0072B2",
    s=70,
    edgecolor="black"
)

plt.axvline(
    0,
    color="red",
    linestyle="--",
    label="No Change"
)

for value, district in zip(
    sorted_changes,
    sorted_districts
):

    plt.annotate(
        f"{value:+.1f}%",
        (value, district),
        xytext=(5, 0),
        textcoords="offset points"
    )

plt.xlabel("Price Change (%)")
plt.ylabel("District")
plt.title("Sorted District Price Changes")
plt.legend()

plt.tight_layout()
plt.savefig("DSA0601_Charts/task11_sorted_dotplot.png")
plt.show()

# Integrated bulletin

with plt.rc_context(STYLE):

    fig, axes = plt.subplots(
        2, 2,
        figsize=(12, 9)
    )

    # Panel 1: Market arrivals and prices

    positive = arrivals > 0

    axes[0, 0].scatter(
        arrivals[positive],
        prices[positive],
        color="#0072B2",
        s=70
    )

    axes[0, 0].set_xscale("log")
    axes[0, 0].set_title("Market Arrivals and Prices")
    axes[0, 0].set_xlabel("Arrivals (Tonnes)")
    axes[0, 0].set_ylabel("Price (Rs/Quintal)")

    # Panel 2: Tomato price comparison

    axes[0, 1].scatter(
        tomato_2024,
        tomato_2025,
        color="#009E73"
    )

    axes[0, 1].plot(
        [10, 50],
        [10, 50],
        "r--"
    )

    axes[0, 1].set_aspect("equal")
    axes[0, 1].set_title("Tomato Price Comparison")
    axes[0, 1].set_xlabel("2024")
    axes[0, 1].set_ylabel("2025")

    # Panel 3: District price changes

    axes[1, 0].barh(
        districts,
        price_change,
        color=plt.cm.RdBu_r(
            norm(price_change)
        )
    )

    axes[1, 0].axvline(0, color="black")
    axes[1, 0].set_title("District Price Change")
    axes[1, 0].set_xlabel("Change (%)")

    # Panel 4: Onion prices

    axes[1, 1].plot(
        months,
        onion_prices,
        marker="o",
        color="#D55E00"
    )

    axes[1, 1].set_title("Monthly Onion Prices")
    axes[1, 1].set_ylabel("Price (Rs/kg)")

    plt.suptitle(
        "AGRICULTURAL MARKET MONTHLY BULLETIN - 2025",
        fontsize=14,
        fontweight="bold"
    )

    plt.tight_layout()

    plt.savefig(
        "DSA0601_Charts/task11_integrated_bulletin.png"
    )

    plt.show()

# ============================================================
# FINAL SUMMARY
# ============================================================

print("\n========================================")
print("DSA0601 ASSIGNMENT 1 COMPLETED")
print("Name: Jashwanth.G.R")
print("Register No: 192524384")
print("Course: DSA0601")
print("========================================")

print("\nAll generated charts are saved in:")
print("DSA0601_Charts")


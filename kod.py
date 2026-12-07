import streamlit as st
import matplotlib.pyplot as plt
import numpy as np

st.set_page_config(page_title="Świąteczna Kartka", layout="centered")
st.title("🎄 Interaktywna Kartka Świąteczna")

# --- Panel boczny z kontrolkami ---
st.sidebar.header("Ustawienia elementów")

# 1. Zmiana koloru ubrania
santa_color = st.sidebar.color_picker("Kolor ubrania Mikołaja", "#d62728")

# 2. Ruszanie ręką bałwana
hand_angle = st.sidebar.slider("Ruch prawej ręki bałwana (Kąt)", min_value=-30.0, max_value=60.0, value=0.0, step=5.0)

# 3. Ruszanie wąsem
moustache_tilt = st.sidebar.slider("Ruch wąsów Mikołaja (Wysokość)", min_value=-0.3, max_value=0.3, value=0.0, step=0.05)

# 4. Pokazywanie prezentów (NOWOŚĆ)
show_gifts = st.sidebar.checkbox("Pokaż prezenty", value=True)

# 5. Ruszanie spadającymi gwiazdami / śniegiem (NOWOŚĆ)
snow_drift = st.sidebar.slider("Kierunek i siła wiatru (Spadanie gwiazd)", min_value=-1.5, max_value=1.5, value=-0.3, step=0.1)

# --- Funkcja rysująca ---
def draw_holiday_scene(santa_color, hand_angle, moustache_tilt, show_gifts, snow_drift):
    fig, ax = plt.subplots(figsize=(8, 8))

    # Tło (nocne niebo)
    ax.set_facecolor('#1a1a3a')
    fig.patch.set_facecolor('#1a1a3a')

    # Ruchome śnieżynki w tle (zależne od suwaka snow_drift)
    np.random.seed(42)
    x_snow = np.random.uniform(-10, 10, 60)
    y_snow = np.random.uniform(-10, 10, 60)
    snow_sizes = np.random.uniform(10, 35, 60)

    # Rysowanie śnieżynek
    for x, y, size in zip(x_snow, y_snow, snow_sizes):
        # Zastosowanie przesunięcia wiatru (snow_drift) do trajektorii spadania
        ax.plot([x, x + snow_drift], [y, y + 0.5], color='white', alpha=0.3, linewidth=size/20)
        ax.scatter(x, y, color='white', s=size, alpha=0.9, edgecolors='none')

    # Funkcja do rysowania gwiazd
    def draw_star(ax, x_center, y_center, radius, color='#f1c40f', zorder=1, alpha=1.0):
        angles = np.linspace(0, 2*np.pi, 11)[:-1]
        radii = np.array([radius, radius/2.5] * 5)
        x = x_center + radii * np.sin(angles)
        y = y_center + radii * np.cos(angles)
        ax.fill(x, y, color=color, zorder=zorder, alpha=alpha)

    # Główna gwiazda betlejemska
    draw_star(ax, x_center=6.5, y_center=6.5, radius=1.0, zorder=2)
    for r in [1.5, 2.0]:
        glow = plt.Circle((6.5, 6.5), 1.0 * r, color='#f1c40f', alpha=0.15, zorder=1)
        ax.add_patch(glow)

    # Dodatkowe gwiazdki
    star_positions = [
        (-8.0, 5.0, 0.3), (-6.0, 7.0, 0.2), (-3.0, 6.0, 0.15),
        (-1.0, 5.5, 0.25), (2.0, 7.5, 0.3), (3.5, 5.0, 0.2),
        (8.5, 3.5, 0.15), (-9.0, 2.0, 0.25), (-5.0, 3.0, 0.15)
    ]
    for x_pos, y_pos, rad in star_positions:
        draw_star(ax, x_center=x_pos, y_center=y_pos, radius=rad, color='#f1c40f', alpha=0.8, zorder=1)

    # Napis
    ax.text(-1.8, 8.2, "Wesołych Świąt!", color='#f1c40f', fontsize=24, fontweight='bold',
            fontstyle='italic', ha='center', va='center', zorder=5,
            bbox=dict(facecolor='#1a1a3a', alpha=0.6, edgecolor='none', boxstyle='round,pad=0.3'))

    # Trawnik/Ziemia
    grass = plt.Rectangle((-10, -10), 20, 1.2, color='#1e4620', zorder=1)
    ax.add_patch(grass)
    snow_drift_ground = plt.Rectangle((-10, -8.9), 20, 0.1, color='#ffffff', alpha=0.7, zorder=1)
    ax.add_patch(snow_drift_ground)

    # Warunkowe rysowanie prezentów
    if show_gifts:
        gift1 = plt.Rectangle((-7.5, -8.8), 2.2, 1.8, color='#3498db', zorder=2)
        ax.add_patch(gift1)
        ax.plot([-6.4, -6.4], [-8.8, -7.0], color='#e74c3c', linewidth=4, zorder=3)
        ax.plot([-7.5, -5.3], [-7.9, -7.9], color='#e74c3c', linewidth=4, zorder=3)
        ax.scatter([-6.4], [-7.0], color='#e74c3c', s=150, marker='8', zorder=4)

        gift2 = plt.Rectangle((-5.0, -8.8), 1.6, 1.3, color='#2ecc71', zorder=2)
        ax.add_patch(gift2)
        ax.plot([-4.2, -4.2], [-8.8, -7.5], color='#f1c40f', linewidth=3, zorder=3)
        ax.plot([-5.0, -3.4], [-8.15, -8.15], color='#f1c40f', linewidth=3, zorder=3)
        ax.scatter([-4.2], [-7.5], color='#f1c40f', s=100, marker='8', zorder=4)

        gift3 = plt.Rectangle((-7.0, -7.0), 1.2, 1.0, angle=-10, color='#9b59b6', zorder=3)
        ax.add_patch(gift3)
        ax.scatter([-6.5], [-6.4], color='#f1c40f', s=80, marker='*', zorder=4)

        gift4 = plt.Rectangle((-8.8, -8.8), 1.1, 1.5, color='#e67e22', zorder=2)
        ax.add_patch(gift4)
        ax.plot([-8.25, -8.25], [-8.8, -7.3], color='#2980b9', linewidth=3, zorder=3)
        ax.scatter([-8.25], [-7.3], color='#2980b9', s=60, marker='o', zorder=4)

        gift5 = plt.Rectangle((-6.0, -7.1), 1.8, 0.8, angle=8, color='#f1c40f', zorder=3)
        ax.add_patch(gift5)
        ax.plot([-5.1, -5.25], [-7.0, -6.0], color='#e74c3c', linewidth=2, zorder=4)
        ax.scatter([-5.15], [-6.0], color='#e74c3c', s=50, marker='X', zorder=5)

        gift6 = plt.Rectangle((-7.8, -5.8), 0.8, 0.8, angle=5, color='#e74c3c', zorder=4)
        ax.add_patch(gift6)
        ax.scatter([-7.4], [-5.0], color='#ffffff', s=40, marker='p', zorder=5)

    # Bałwan
    snowball_bottom = plt.Circle((5.5, -7.5), 1.5, facecolor='#ffffff', edgecolor='#e2ebf0', linewidth=1.5, zorder=2)
    ax.add_patch(snowball_bottom)
    snowball_middle = plt.Circle((5.5, -5.3), 1.1, facecolor='#ffffff', edgecolor='#e2ebf0', linewidth=1.5, zorder=2)
    ax.add_patch(snowball_middle)
    snowball_top = plt.Circle((5.5, -3.6), 0.8, facecolor='#ffffff', edgecolor='#e2ebf0', linewidth=1.5, zorder=2)
    ax.add_patch(snowball_top)

    ax.scatter([5.5], [-5.0], color='#2c3e50', s=40, zorder=3)
    ax.scatter([5.5], [-5.6], color='#2c3e50', s=40, zorder=3)
    ax.scatter([5.5], [-6.2], color='#2c3e50', s=40, zorder=3)

    ax.scatter([5.25], [-3.4], color='#2c3e50', s=25, zorder=3)
    ax.scatter([5.75], [-3.4], color='#2c3e50', s=25, zorder=3)

    nose_x = [5.5, 6.3, 5.5]
    nose_y = [-3.6, -3.7, -3.8]
    ax.fill(nose_x, nose_y, color='#e67e22', zorder=3)

    smile_x = [5.1, 5.25, 5.5, 5.75, 5.9]
    smile_y = [-3.8, -3.92, -3.95, -3.92, -3.8]
    ax.plot(smile_x, smile_y, color='#2c3e50', linewidth=2.5, solid_capstyle='round', zorder=3)

    hat_brim = plt.Rectangle((4.4, -2.9), 2.2, 0.25, color='#2c3e50', zorder=3)
    ax.add_patch(hat_brim)
    hat_top = plt.Rectangle((4.8, -2.65), 1.4, 1.1, color='#2c3e50', zorder=3)
    ax.add_patch(hat_top)
    hat_ribbon = plt.Rectangle((4.8, -2.65), 1.4, 0.2, color='#e74c3c', zorder=4)
    ax.add_patch(hat_ribbon)

    # Rączki bałwana
    ax.plot([4.4, 3.2], [-5.3, -4.7], color='#5d4037', linewidth=3, zorder=1) # Lewa
    ax.plot([3.2, 2.9], [-4.7, -4.3], color='#5d4037', linewidth=2.5, zorder=1)
    ax.plot([3.2, 2.8], [-4.7, -4.9], color='#5d4037', linewidth=2.5, zorder=1)

    # Dynamiczna prawa rączka bałwana na podstawie kąta
    rad_angle = np.radians(hand_angle)
    hand_end_x = 6.6 + 1.2 * np.cos(rad_angle)
    hand_end_y = -5.3 + 1.2 * np.sin(rad_angle)
    ax.plot([6.6, hand_end_x], [-5.3, hand_end_y], color='#5d4037', linewidth=3, zorder=1)
    # Palce prawej ręki
    ax.plot([hand_end_x, hand_end_x + 0.3 * np.cos(rad_angle + 0.3)], [hand_end_y, hand_end_y + 0.3 * np.sin(rad_angle + 0.3)], color='#5d4037', linewidth=2.5, zorder=1)
    ax.plot([hand_end_x, hand_end_x + 0.3 * np.cos(rad_angle - 0.3)], [hand_end_y, hand_end_y + 0.3 * np.sin(rad_angle - 0.3)], color='#5d4037', linewidth=2.5, zorder=1)

    # Mikołaj
    # Nogi
    ax.fill([-1.5, -0.5, -0.5, -1.5], [-8, -8, -9.0, -9.0], color=santa_color, zorder=2)
    boot_l = plt.Rectangle((-1.9, -9.4), 1.4, 0.5, color='#111111', zorder=3)
    ax.add_patch(boot_l)
    ax.fill([0.5, 1.5, 1.5, 0.5], [-8, -8, -9.0, -9.0], color=santa_color, zorder=2)
    boot_r = plt.Rectangle((0.5, -9.4), 1.4, 0.5, color='#111111', zorder=3)
    ax.add_patch(boot_r)

    # Płaszcz
    coat_x = [-4, 0, 4, -4]
    coat_y = [-8, 2, -8, -8]
    ax.fill(coat_x, coat_y, color=santa_color, edgecolor='#b21818', linewidth=2, zorder=2)

    fur_x = [-4.2, 4.2, 3.8, -3.8]
    fur_y = [-8, -8, -7, -7]
    ax.fill(fur_x, fur_y, color='white', zorder=2)

    # Pas
    belt_x = [-2.2, 2.2, 2, -2]
    belt_y = [-4, -4, -3, -3]
    ax.fill(belt_x, belt_y, color='#2c3e50', zorder=2)

    buckle = plt.Rectangle((-0.6, -4.2), 1.2, 1.4, color='#f1c40f', zorder=4)
    ax.add_patch(buckle)
    buckle_inner = plt.Rectangle((-0.3, -3.9), 0.6, 0.8, color='#2c3e50', zorder=5)
    ax.add_patch(buckle_inner)

    # Broda
    beard = plt.Circle((0, 0), 2.2, color='#f4f6f7', zorder=2)
    ax.add_patch(beard)

    # Twarz
    face = plt.Circle((0, 0.8), 1.3, color='#fbc5b1', zorder=3)
    ax.add_patch(face)

    # Oczy
    eye_l = plt.Circle((-0.4, 1.0), 0.15, color='#2c3e50', zorder=4)
    eye_r = plt.Circle((0.4, 1.0), 0.15, color='#2c3e50', zorder=4)
    ax.add_patch(eye_l)
    ax.add_patch(eye_r)

    sparkle_l = plt.Circle((-0.37, 1.05), 0.04, color='white', zorder=5)
    sparkle_r = plt.Circle((0.43, 1.05), 0.04, color='white', zorder=5)
    ax.add_patch(sparkle_l)
    ax.add_patch(sparkle_r)

    # Policzki i nos
    cheek_l = plt.Circle((-0.8, 0.6), 0.25, color='#f1948a', alpha=0.6, zorder=4)
    cheek_r = plt.Circle((0.8, 0.6), 0.25, color='#f1948a', alpha=0.6, zorder=4)
    ax.add_patch(cheek_l)
    ax.add_patch(cheek_r)

    nose = plt.Circle((0, 0.6), 0.22, color='#e74c3c', zorder=5)
    ax.add_patch(nose)

    # Dynamiczne wąsy
    moustache_l = plt.Polygon([[-0.8, 0.3 + moustache_tilt], [0, 0.5], [-0.1, 0.1]], color='white', zorder=5)
    moustache_r = plt.Polygon([[0.8, 0.3 + moustache_tilt], [0, 0.5], [0.1, 0.1]], color='white', zorder=5)
    ax.add_patch(moustache_l)
    ax.add_patch(moustache_r)

    # Czapka
    hat_x = [-1.3, 0, 1.3]
    hat_y = [1.8, 4.5, 1.8]
    ax.fill(hat_x, hat_y, color=santa_color, zorder=3)

    hat_fur = plt.Rectangle((-1.4, 1.6), 2.8, 0.5, color='white', zorder=4)
    ax.add_patch(hat_fur)

    pompon = plt.Circle((0, 4.6), 0.4, color='white', zorder=4)
    ax.add_patch(pompon)

    # Rękawice
    glove_l = plt.Circle((-2.5, -3), 0.5, color=santa_color, zorder=3)
    glove_r = plt.Circle((2.5, -3), 0.5, color=santa_color, zorder=3)
    ax.add_patch(glove_l)
    ax.add_patch(glove_r)

    ax.set_xlim(-10, 10)
    ax.set_ylim(-10, 10)
    ax.set_aspect('equal')
    ax.axis('off')
    return fig

# Generowanie i renderowanie wykresu
fig = draw_holiday_scene(santa_color, hand_angle, moustache_tilt, show_gifts, snow_drift)
st.pyplot(fig)

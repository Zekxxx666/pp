speed = list(map(int, input("введите скорость в метрах в сек а потом в км в час:").split))

m_per_sek_in_km_per_hour  = speed[0] * 3,6

if m_per_sek_in_km_per_hour > speed[1]:
    print(f"{speed[0]}м/c больше {speed[1]}км/ч")
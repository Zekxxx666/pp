progress = list(map(int, input().split()))
progress_step = progress[1] - progress[0]
print(progress[1] + (progress_step * (progress[2] - 2)))
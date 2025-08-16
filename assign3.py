def selection_sort(arr):
    n = len(arr)
    for i in range(n):
        min_index = i
        for j in range(i + 1, n):
            if arr[j] < arr[min_index]:
                min_index = j
        arr[i], arr[min_index] = arr[min_index], arr[i]

def bubble_sort(arr):
    n = len(arr)
    for i in range(n):
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]

# Input: FY student scores
n = int(input("Enter number of FY students: "))
scores = []
for i in range(n):
    score = float(input(f"Enter score for student {i+1}: "))
    scores.append(score)

# Sorting using Selection Sort
scores_selection = scores.copy()
selection_sort(scores_selection)
print("\nScores sorted using Selection Sort:", scores_selection)
print("Top 5 Scores (Selection Sort):", scores_selection[-5:][::-1])

# Sorting using Bubble Sort
scores_bubble = scores.copy()
bubble_sort(scores_bubble)
print("\nScores sorted using Bubble Sort:", scores_bubble)
print("Top 5 Scores (Bubble Sort):", scores_bubble[-5:][::-1])
from analysis import load_data, department_average, numpy_stats
from visualization import plot_average_subjects, plot_heatmap, plot_study_vs_marks

df = load_data("data/students.csv")

print("\nTop Students")
print(df.sort_values("Average", ascending=False))

print("\nDepartment Average")
print(department_average(df))

print("\nNumPy Statistics")
print(numpy_stats(df))

plot_average_subjects(df)
plot_heatmap(df)
plot_study_vs_marks(df)

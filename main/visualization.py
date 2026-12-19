import matplotlib.pyplot as plt
import seaborn as sns

def plot_average_subjects(df):
    avg = df[["Math","Science","English"]].mean()
    plt.figure(figsize=(6,4))
    plt.bar(avg.index, avg.values)
    plt.title("Average Marks by Subject")
    plt.show()

def plot_heatmap(df):
    plt.figure(figsize=(6,4))
    sns.heatmap(df.corr(numeric_only=True), annot=True, cmap="coolwarm")
    plt.show()

def plot_study_vs_marks(df):
    plt.figure(figsize=(6,4))
    sns.scatterplot(data=df, x="StudyHours", y="Average")
    plt.show()

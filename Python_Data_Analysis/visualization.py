
import matplotlib.pyplot as plt

def create_graph(df):

    plt.bar(df["Name"], df["Total"])

    plt.title("Student Performance Analysis")
    plt.xlabel("Student Name")
    plt.ylabel("Total Marks")

    plt.tight_layout()
    plt.show()

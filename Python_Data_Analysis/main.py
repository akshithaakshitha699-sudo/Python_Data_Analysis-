
from analysis import analyze_data
from visualization import create_graph

print("================================")
print(" STUDENT PERFORMANCE ANALYSIS")
print("================================")

df = analyze_data()

create_graph(df)

print("\nAnalysis Completed Successfully!")

import matplotlib.pyplot as plt

# vertical bar chart 
# categories=['A','B','C','D']
# values=[2,3,5,9]

# plt.bar(categories,values)
# plt.xlabel("Categories")
# plt.ylabel("Values")
# plt.title("vertical bar chart")
# plt.show()

# # horizontal bar chart
# categories=['A','B','C','D']
# values=[2,3,5,9]

# plt.barh(categories,values)
# plt.xlabel("Categories")
# plt.ylabel("Values")
# plt.title("horizontal bar chart")
# plt.show()

# Customized Bar Chart
names = ["Python", "Java", "C++", "JavaScript"]
marks = [85, 70, 60, 90]

plt.bar(names, marks, label="Marks")

plt.xlabel("Programming Languages")
plt.ylabel("Marks")
plt.title("Programming Languages Marks")

plt.ylim(0, 100)
plt.yticks(range(0, 101, 10))

plt.grid(axis="y", linestyle=":", alpha=0.5)

plt.legend()
plt.show()


# Customized Bar Chart with Colors and Patterns

names = ["Python", "Java", "C++", "JavaScript"]
marks = [85, 70, 60, 90]

colors = ["skyblue", "orange", "lightgreen", "violet"]
patterns = ["//", "\\", "xx", ".."]

bars = []

for name, mark, color, pattern in zip(names, marks, colors, patterns):
    bar = plt.bar(
        name,
        mark,
        color=color,
        edgecolor="black",
        hatch=pattern,
        width=1
    )
    bars.extend(bar)

plt.xlabel("Programming Languages")
plt.ylabel("Marks")
plt.title("Programming Languages Marks")

plt.ylim(0, 100)
plt.yticks(range(0, 101, 10))

plt.grid(axis="y", linestyle=":", alpha=0.5)

# Marks bar ke upar
for bar, mark in zip(bars, marks):
    plt.text(
        bar.get_x() + bar.get_width() / 8,                       
        mark -20,
        str(mark),
        ha="center",
        va="bottom",
        fontweight="bold"
    )

plt.legend(["Marks"])

plt.show()
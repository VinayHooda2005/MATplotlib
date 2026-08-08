import matplotlib.pyplot as plt

# Customized Line Chart
x=[2,4,6,8]
y=[3,6,9,12]

plt.plot(x,y,label="line",color="red",marker="o",linewidth=2,linestyle="-.")
for a,b in zip(x,y):
    plt.text(a,b,f"[{a},{b}]")
plt.xlabel("X-Axis")
plt.ylabel("Y-Axis")

plt.xlim(0,6)
plt.ylim(0,12)

plt.xticks(range(0,13))
plt.yticks(range(0,13))

plt.title("Customized Line Chart")
plt.legend()
plt.grid(True,linestyle=":",alpha=0.5)
plt.show()

# simple line chart with axis
x=[1,2,3,4,5]
y=[2,3,5,7,8]

plt.plot(x,y)
plt.show()

x=[1.5,2,3.5,4]
y=[2,2.5,3.8,6]

plt.plot(x,y)
plt.show()

# line chart with inline arguments in function with grid 

plt.plot([1,2,3,4],[2,4,6,8],marker="o")

for x,y in zip([1,2,3,4,],[2,4,6,8]):
    plt.text(x,y,f"({x},{y})")
plt.grid(True)
plt.show()

# labels and titles

plt.plot([1,2,3,4],[2,4,6,8],"o-")

for x,y in zip([1,2,3,4,],[2,4,6,8]):
    plt.text(x,y,f"({x},{y})")
plt.grid(True)
plt.xlabel("X-Axis")
plt.ylabel("Y-Axis")
plt.title("simple line chart")
plt.show()

# chart with legends
x=[1.5,2,3.5,4]
y=[2,2.5,3.8,6]
plt.plot(x,y,label="line",color="green")
plt.legend()
plt.show()





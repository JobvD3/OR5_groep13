import matplotlib.pyplot as plt

import greedy_constructive_heuristic as gch
import greedy_constructive_heuristic_general as gchg
import simulated_annealing_meta_heuristic as sam
import simulated_annealing_meta_heuristic_general as samg
import result_functions as rf

# [orders, machines, setups] = gch.import_data_month("november")

# [orders1, machines1] = gch.greedy_constructive(orders, machines, setups)

# print(orders1)
# print(orders1.Penalty_order.sum())

# orders2, candidates, accepted, best = sam.simulated_annealing(orders1, machines1, setups, 5000, 5000, 50)

# gantt = rf.make_gantt_chart(orders2[0])
# print(orders2[0])
# print(orders2[1])

# # img_sa = rf.visualize_simulated_annealing(accepted_solutions=accepted, best_solutions=best, animation=True, save=True)
# # plt.show()

tasks = gchg.import_data_tasks(file="PaintShop - November 2026.xlsx", sheet="Orders")
workers = gchg.import_data_workers(file="PaintShop - November 2026.xlsx", sheet="Machines")
setups = gchg.import_data_setup(file="PaintShop - November 2026.xlsx", sheet="Setups")

[Greedy, workers2] = gchg.greedy_constructive(tasks, workers, setups)
print(Greedy)
print(Greedy.objective.sum())
orders2, candidates, accepted, best = samg.simulated_annealing(Greedy, workers2, setups, 5000, 10, 50)
print(orders2[0])
print(orders2[1])
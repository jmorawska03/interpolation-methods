import pandas as pd
from interpolation import scale, node_values, lagrange_interpolation, spline_interpolation
from plots_for_project import plot_interpolation

# Reading file with data
def read_file_csv(filename):
    file = pd.read_csv(filename)
    return file

def read_file_txt(filename):
    file = pd.read_csv(filename, sep='\s+', header=None, names=["Dystans (m)", "Wysokość (m)"])
    return file

path_1 = read_file_txt('DATA/tczew_starogard.txt')
path_2 = read_file_csv('DATA/MountEverest.csv')
distance_1 = path_1["Dystans (m)"].to_list()
distance_2 = path_2["Dystans (m)"].to_list()
height_1 = path_1["Wysokość (m)"].to_list()
height_2 = path_2["Wysokość (m)"].to_list()

scaled_distance_domain_1 = scale(distance_1, distance_1[0], distance_1[-1], -1, 1)
scaled_distance_domain_2 = scale(distance_2, distance_2[0], distance_2[-1], -1, 1)
node_number = [5, 11, 21, 43]

for number in node_number:
    u_result_route_1 = []
    ch_result_route_1 = []
    u_result_route_2 = []
    ch_result_route_2 = []
    u_s_result_route_1 = []
    u_s_result_route_2 = []
    u_node_1_scaled, u_value_1, ch_node_1_scaled, ch_value_1 = node_values(scaled_distance_domain_1, height_1, number)
    u_node_2_scaled, u_value_2, ch_node_2_scaled, ch_value_2 = node_values(scaled_distance_domain_2, height_2, number)

    for d1, d2 in zip(scaled_distance_domain_1, scaled_distance_domain_2):
        u_result_route_1.append(lagrange_interpolation(d1, u_node_1_scaled, u_value_1, number))
        ch_result_route_1.append(lagrange_interpolation(d1, ch_node_1_scaled, ch_value_1, number))
        u_s_result_route_1.append(spline_interpolation(d1, u_node_1_scaled, u_value_1, number))
        u_result_route_2.append(lagrange_interpolation(d2, u_node_2_scaled, u_value_2, number))
        ch_result_route_2.append(lagrange_interpolation(d2, ch_node_2_scaled, ch_value_2, number))
        u_s_result_route_2.append(spline_interpolation(d2, u_node_2_scaled, u_value_2, number))

    u_node_1 = scale(u_node_1_scaled, -1, 1, distance_1[0], distance_1[-1])
    ch_node_1 = scale(ch_node_1_scaled, -1, 1, distance_1[0], distance_1[-1])
    u_node_2 = scale(u_node_2_scaled, -1, 1, distance_2[0], distance_2[-1])
    ch_node_2 = scale(ch_node_2_scaled, -1, 1, distance_2[0], distance_2[-1])

    plot_interpolation(distance_1, height_1, u_node_1, u_value_1, u_result_route_1, f"Interpolacja Lagrange'a z {number} równoodległymi węzłami. Tczew-Starogard")
    plot_interpolation(distance_1, height_1, ch_node_1, ch_value_1, ch_result_route_1, f"Interpolacja Lagrange'a z {number} węzłami Czebyszewa. Tczew-Starogard")
    plot_interpolation(distance_2, height_2, u_node_2, u_value_2, u_result_route_2, f"Interpolacja Lagrange'a z {number} równoodległymi węzłami. Mount Everest")
    plot_interpolation(distance_2, height_2, ch_node_2, ch_value_2, ch_result_route_2, f"Interpolacja Lagrange'a z {number} węzłami Czebyszewa. Mount Everest")
    plot_interpolation(distance_1, height_1, u_node_1, u_value_1, u_s_result_route_1, f"Interpolacja funkcjami sklejanymi z {number} równoodległymi węzłami. Tczew-Starogard")
    plot_interpolation(distance_2, height_2, u_node_2, u_value_2, u_s_result_route_2, f"Interpolacja funkcjami sklejanymi z {number} równoodległymi węzłami. Mount Everest")



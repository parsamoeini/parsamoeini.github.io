import json
import numpy as np
import matplotlib.pyplot as plt
from scipy.linalg import ishermitian
import matplotlib.cm as cm      
from matplotlib.widgets import Slider
from scipy.signal import find_peaks
from matplotlib.widgets import Button



# paste in your existing functions: unscaled_NH_Hermitian_Hamiltonia_with_input,
# unscaled_Hermitian_Hamiltonia_with_input, scaled_coeff, scaled_Hamiltonian,
# theoretical_green_function, finding_zeros_in_3D_matrix
# (everything except the matplotlib/Slider/GUI functions — you don't need those)

Z_t = 100
Zt = 50
Z0 = 50
K = -0.001 # This is the total loss

aa = 1/50
bb = 1/(50 + 0.1j)


def unscaled_Hermitian_Hamiltonia_with_input(a):


    
    H_unscaled = np.array([
                        [0, a, 0, aa],
                        [a, 0, aa, 0],
                        [0, aa, 0, aa],
                        [aa, 0, aa, 0],
                        ], dtype=complex)       # Cycle c4
    

    return H_unscaled

def unscaled_NH_Hermitian_Hamiltonia_with_input(a):


    
    H_unscaled = np.array([
                        [0, a, 0, aa],
                        [0, 0, aa, 0],
                        [0, aa, 0, aa],
                        [aa, 0, aa, 0],
                        ], dtype=complex)       # Cycle c4
    

    return H_unscaled

def scaled_coeff(H_unscaled):
    N, M = np.shape(H_unscaled)
    sigma = np.zeros((N))
    if not ishermitian(H_unscaled):
        for i in range(0, N):
            if np.sum(H_unscaled[i, :]) == 0:
                sigma = np.ones(N)
                return sigma
    for i in range(0, N):
        sigma[i] = 1/(np.emath.sqrt(np.sum(H_unscaled[i, :])))
        
    return sigma



def scaled_Hamiltonian(H_unscaled):
    ''' This function returns sigma vector and scaled Hamiltonian'''
    N, M = np.shape(H_unscaled) ## getting the N from the matrix
    sigma = np.zeros((N))
    H_scaled = np.zeros((N, M), dtype=complex)

    sigma = scaled_coeff(H_unscaled)

    for i in range(0, N):
        for j in range(0, M):
            H_scaled[i, j] = sigma[i] * H_unscaled[i, j] * sigma[j]


    return H_scaled



def theoretical_green_function(H_unscaled, energy_domain):

    H = scaled_Hamiltonian(H_unscaled)
    # H = H_unscaled
    N, M = np.shape(H) 
    p = len(energy_domain)
    g = np.zeros((p, N, M), dtype="complex")
    hamiltonian = np.zeros((p, N, M), dtype="complex")
    imag = np.zeros((N, M), dtype="complex")
    # imag_part = -0.00001
    # imag[0, 1] = 1j*imag_part
    # imag[1, 0] = 1j*imag_part


    # for i, e in enumerate(energy_domain):
    #     e = -e
    #     g[i, :, :] = np.linalg.pinv(-H + (e+1j*K)*np.eye(N))


    ############## a more realistic model:
    for i, e in enumerate(energy_domain):
        # H_uns = H_unscaled
        # H_uns[0, 1] = (aa) + 1j*(e/np.sqrt(1-e**2)) * (1/100) /10
        # H = scaled_Hamiltonian(H_uns)
        hamiltonian[i, :, :] = H
        # imag_part = -0.1
        # imag[0, 1] = 1j*imag_part
        e = -e
        g[i, :, :] = np.linalg.pinv(-H + (e+1j*K)*np.eye(N))
    
    # print("inside the function: \n", H)
    return g, hamiltonian



def finding_zeros_in_3D_matrix(freq, A):
    p, m, n = A.shape
    # fig, ax = plt.subplots(1, 1)
    inf = []; 
    det = []
    for i in range(0, p):

        det0 = np.linalg.det(A[i, :, :])
        det.append(det0)
        if np.abs(det0) > 1e8:
            inf.append(freq[i])

            
    # ax.plot(freq, np.real(det))
    # ax.plot(freq, np.imag(det))
    # ax.plot(freq, np.abs(det))
    # ax.grid()
    
    if len(inf) != 0:
        print(np.max(inf))
    return np.abs(det)






def perturb_Hermitian_Hamiltonian_GUI():
  # --- Initialization ---
    energy_domain = np.linspace(-0.1, 0.1, 10000)
    H = unscaled_Hermitian_Hamiltonia_with_input(aa)

    # Initial deformation
    # (Assuming 'aa' is defined elsewhere in your code)

    # Calculating initial Green's function and zeros
    green_function, H = theoretical_green_function(H, energy_domain)
    initial_dets = finding_zeros_in_3D_matrix(energy_domain, green_function)

    # --- Plot Setup ---
    fig, ax = plt.subplots()
    plt.subplots_adjust(left=0.15, bottom=0.25)
    ax.grid(True, linestyle='--', alpha=0.6)
    # Capture the line object so we can update its data later
    # (Using placeholder x-values matching the length of the output data)
    x_data = np.arange(len(initial_dets)) 
    line, = ax.plot(x_data, initial_dets) 
    # --- Slider Setup ---
    axb = plt.axes([0.15, 0.1, 0.65, 0.03])
    sb = Slider(axb, 'a', aa - aa/100, aa + aa/100, valinit=aa)

    # --- Update Function ---
    def update(val):
        # Use global to modify the outer Hamiltonian matrix

        H = unscaled_Hermitian_Hamiltonia_with_input(val)
        # Calculate new data
        gf, H = theoretical_green_function(H, energy_domain)
        new_dets = finding_zeros_in_3D_matrix(energy_domain, gf)
        
        # Update the existing plot line instead of drawing a new one
        line.set_ydata(new_dets)
        
        
        # Rescale the y-axis dynamically if the new data limits change
        ax.relim()
        ax.autoscale_view()
        
        # Force a redraw of the canvas
        fig.canvas.draw_idle()
        

    sb.on_changed(update)
    plt.show()
    
# def finding_two_maximums(arr):
   

#     # Find the maximum value
#     max_val = np.max(arr)

#     # Get all indices where the element equals the max value
#     indices = np.argwhere(arr == max_val).flatten()

#     return max_val, indices

def finding_two_maximums(new_dets):
    """
    Finds the two most prominent peaks in the data array robustly.
    """
    # 1. Locate all local maxima (peaks)
    # 'distance=50' ensures it won't mistake tiny noise fluctuations as separate peaks.
    # Adjust distance based on how far apart your energy bands typically are.
    peak_indices, _ = find_peaks(new_dets, distance=50)
    
    if len(peak_indices) < 2:
        # Fallback: if find_peaks fails to get 2 distinct peaks, sort by raw magnitude
        sorted_indices = np.argsort(new_dets)[-2:]
        indices = np.sort(sorted_indices)
        max_val = np.mean(new_dets[indices])
        return max_val, indices

    # 2. Extract the actual values at those peak locations
    peak_values = new_dets[peak_indices]
    
    # 3. Take the top 2 highest peaks from the discovered pool
    top_2_relative_indices = np.argsort(peak_values)[-2:]
    actual_indices = peak_indices[top_2_relative_indices]
    
    # Sort them horizontally so indices[0] is always left and indices[1] is right
    actual_indices = np.sort(actual_indices)
    
    # Get the average height of these two peaks for your line/arrow placement
    max_val = np.mean(new_dets[actual_indices])
    
    return max_val, actual_indices



aa = 1/50

def export(filename, hamiltonian_fn, a_min, a_max, aa_ref, n_a=60, n_e=2000):
    a_grid = np.linspace(a_min, a_max, n_a)
    energy_domain = np.linspace(-0.5, 0.5, n_e)
    dets_all = []
    peak_x0, peak_x1, peak_y, peak_dist, peak_dval = [], [], [], [], []

    for a_val in a_grid:
        H = hamiltonian_fn(a_val)
        gf, _ = theoretical_green_function(H, energy_domain)
        dets = finding_zeros_in_3D_matrix(energy_domain, gf)
        dets_all.append(dets.tolist())

        max_val, indices = finding_two_maximums(dets)
        if len(indices) >= 2:
            i0, i1 = indices[0], indices[1]
            peak_x0.append(float(energy_domain[i0]))
            peak_x1.append(float(energy_domain[i1]))
            peak_y.append(float(max_val))
            peak_dist.append(float(abs(energy_domain[i0] - energy_domain[i1])))
        else:
            peak_x0.append(None); peak_x1.append(None)
            peak_y.append(None); peak_dist.append(None)

        peak_dval.append(float(abs(a_val - aa_ref)))

    payload = {
        "energy": energy_domain.tolist(),
        "a_values": a_grid.tolist(),
        "dets": dets_all,
        "peak_x0": peak_x0,
        "peak_x1": peak_x1,
        "peak_y": peak_y,
        "peak_dist": peak_dist,
        "peak_dval": peak_dval,
    }
    with open(filename, "w") as f:
        json.dump(payload, f)
    print(f"wrote {filename}")

export("nh_sweep_hermitian.json", unscaled_Hermitian_Hamiltonia_with_input, aa - aa/10, aa + aa/10, aa)
export("nh_sweep_nonhermitian.json", unscaled_NH_Hermitian_Hamiltonia_with_input, aa - aa/10, aa + aa/10, aa)


# export("nh_sweep_hermitian.json", unscaled_Hermitian_Hamiltonia_with_input, aa - aa/10, aa + aa/10)
# export("nh_sweep_nonhermitian.json", unscaled_NH_Hermitian_Hamiltonia_with_input, aa - aa/10, aa + aa/10)
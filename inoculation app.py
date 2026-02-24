import customtkinter as ctk
from tkinter import messagebox

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

class BioCalcGUI(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("BioCalc Pro: Additive Inoculation")
        # Increased height slightly to fit the equation box
        self.geometry("750x550") 

        self.grid_columnconfigure(0, weight=1)
        self.grid_columnconfigure(1, weight=1)

        # --- LEFT SIDE: INPUTS ---
        self.in_frame = ctk.CTkFrame(self)
        self.in_frame.grid(row=0, column=0, padx=20, pady=20, sticky="nsew")

        ctk.CTkLabel(self.in_frame, text="INPUT PARAMETERS", font=("Segoe UI", 16, "bold")).pack(pady=10)
        
        self.od_read = self.add_input(self.in_frame, "Inoculum Reading (e.g. 0.161):", "0.161")
        self.dilution = self.add_input(self.in_frame, "Dilution (e.g. 100):", "100")
        self.v_initial = self.add_input(self.in_frame, "INITIAL Media Volume (mL):", "1000")
        self.target_od = self.add_input(self.in_frame, "Target Final OD:", "0.3")
        self.offset = self.add_input(self.in_frame, "Media Baseline OD:", "0.083")

        # --- RIGHT SIDE: RESULTS ---
        self.res_frame = ctk.CTkFrame(self)
        self.res_frame.grid(row=0, column=1, padx=20, pady=20, sticky="nsew")

        self.calc_btn = ctk.CTkButton(
            self.res_frame, 
            text="CALCULATE ADDITION", 
            height=60, 
            fg_color="#d35400",
            font=("Segoe UI", 18, "bold"),
            command=self.do_math
        )
        self.calc_btn.pack(pady=(20, 10), padx=20, fill="x")

        self.result_box = ctk.CTkTextbox(self.res_frame, height=150, font=("Consolas", 18), fg_color="#10172a")
        self.result_box.pack(pady=10, padx=20, fill="both")
        self.result_box.insert("0.0", "Ready for calculation...")

        # --- BOTTOM: EQUATION DISPLAY ---
        self.eq_frame = ctk.CTkFrame(self, fg_color="#1e293b")
        self.eq_frame.grid(row=1, column=0, columnspan=2, padx=20, pady=(0, 20), sticky="ew")

        equation_text = (
            "MATHEMATICAL MODEL (Additive Volume):\n"
            "V_inoc = [ V_init * (OD_target - OD_media) ] / [ (OD_read * Dilution) - OD_target ]"
        )
        self.eq_label = ctk.CTkLabel(self.eq_frame, text=equation_text, font=("Consolas", 12, "italic"), text_color="#94a3b8")
        self.eq_label.pack(pady=10)

    def add_input(self, frame, label_text, default_val):
        lbl = ctk.CTkLabel(frame, text=label_text, font=("Segoe UI", 12))
        lbl.pack(anchor="w", padx=20)
        entry = ctk.CTkEntry(frame, height=28)
        entry.insert(0, default_val)
        entry.pack(pady=(0, 5), padx=20, fill="x")
        return entry

    def do_math(self):
        try:
            # Calculation
            c1 = float(self.od_read.get()) * float(self.dilution.get())
            v_initial = float(self.v_initial.get())
            target_od = float(self.target_od.get())
            media_od = float(self.offset.get())

            # The Additive Equation
            vol_inoc = (v_initial * (target_od - media_od)) / (c1 - target_od)
            v_final = v_initial + vol_inoc

            self.result_box.delete("0.0", "end")
            res = (
                f"--- PROTOCOL ---\n\n"
                f"ADD INOCULUM: {vol_inoc:.2f} mL\n"
                f"TO INITIAL:   {v_initial:.0f} mL\n"
                f"--------------------------\n"
                f"FINAL VOL:    {v_final:.2f} mL"
            )
            self.result_box.insert("0.0", res)
            self.result_box.configure(text_color="#e67e22")

        except Exception as e:
            messagebox.showerror("Error", "Please check your inputs.")

if __name__ == "__main__":
    app = BioCalcGUI()
    app.mainloop()
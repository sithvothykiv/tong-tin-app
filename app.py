from decimal import Decimal, ROUND_HALF_UP, getcontext

getcontext().prec = 28
Q = Decimal("0.01")

def D(x):
    return Decimal(str(x))

def money(x: Decimal) -> Decimal:
    return x.quantize(Q, rounding=ROUND_HALF_UP)

def tong_tin_calculation(
    amount,
    number_of_stay,
    number_of_gone,
    rate_amount=None,
    rate_diff=None
):
    amount = D(amount)

    # Determine gone rate
    if rate_amount is not None:
        gone_rate = D(rate_amount)
    elif rate_diff is not None:
        gone_rate = amount - D(rate_diff)
    else:
        raise ValueError("Either rate_amount or rate_diff must be provided")

    stay_total = money(D(number_of_stay) * amount)
    gone_total = money(D(number_of_gone) * gone_rate)

    total = money(stay_total + gone_total - amount)

    return {
        "amount": money(amount),
        "gone_rate": money(gone_rate),
        "stay_total": stay_total,
        "gone_total": gone_total,
        "grand_total": total
    }

# -------------------------
# Simple Tkinter UI
# -------------------------
if __name__ == "__main__":
    # Try to start the Tkinter GUI. If Tkinter is unavailable or fails to initialize
    # (common on macOS when Tcl/Tk versions mismatch), fall back to a simple CLI mode.
    try:
        import tkinter as tk
        from tkinter import ttk, messagebox

        def on_rate_type_change():
            if rate_type.get() == "amount":
                rate_label.config(text="Gone Rate (rate_amount)")
            else:
                rate_label.config(text="Rate Difference (rate_diff)")

        def calculate():
            try:
                a = D(amount_var.get())
                stays = int(stay_var.get())
                gone = int(gone_var.get())
                r_val = rate_var.get()
                if rate_type.get() == "amount":
                    if r_val == "":
                        raise ValueError("Provide gone rate value")
                    res = tong_tin_calculation(
                        amount=a,
                        number_of_stay=stays,
                        number_of_gone=gone,
                        rate_amount=D(r_val),
                    )
                else:
                    if r_val == "":
                        raise ValueError("Provide rate difference value")
                    res = tong_tin_calculation(
                        amount=a,
                        number_of_stay=stays,
                        number_of_gone=gone,
                        rate_diff=D(r_val),
                    )
            except Exception as e:
                messagebox.showerror("Input error", str(e))
                return

            # display results
            amount_val.config(text=f"{res['amount']}")
            gone_rate_val.config(text=f"{res['gone_rate']}")
            stay_total_val.config(text=f"{res['stay_total']}")
            gone_total_val.config(text=f"{res['gone_total']}")
            grand_total_val.config(text=f"{res['grand_total']}")

        def clear():
            amount_var.set("")
            stay_var.set("")
            gone_var.set("")
            rate_var.set("")
            amount_val.config(text="-")
            gone_rate_val.config(text="-")
            stay_total_val.config(text="-")
            gone_total_val.config(text="-")
            grand_total_val.config(text="-")

        root = tk.Tk()
        root.title("Tong Tin Calculator")
        root.geometry("380x320")
        root.resizable(False, False)

        frm = ttk.Frame(root, padding=12)
        frm.pack(fill=tk.BOTH, expand=True)

        # inputs
        amount_var = tk.StringVar(value="20")
        stay_var = tk.StringVar(value="21")
        gone_var = tk.StringVar(value="37")
        rate_var = tk.StringVar(value="2.6")
        rate_type = tk.StringVar(value="diff")

        ttk.Label(frm, text="Base Amount:").grid(column=0, row=0, sticky=tk.W)
        ttk.Entry(frm, textvariable=amount_var, width=20).grid(column=1, row=0, sticky=tk.E)

        ttk.Label(frm, text="Number of Stay:").grid(column=0, row=1, sticky=tk.W)
        ttk.Entry(frm, textvariable=stay_var, width=20).grid(column=1, row=1, sticky=tk.E)

        ttk.Label(frm, text="Number of Gone:").grid(column=0, row=2, sticky=tk.W)
        ttk.Entry(frm, textvariable=gone_var, width=20).grid(column=1, row=2, sticky=tk.E)

        # rate type
        ttk.Label(frm, text="Rate type:").grid(column=0, row=3, sticky=tk.W)
        rb_frame = ttk.Frame(frm)
        rb_frame.grid(column=1, row=3, sticky=tk.E)
        ttk.Radiobutton(rb_frame, text="Rate Amount", variable=rate_type, value="amount", command=on_rate_type_change).pack(side=tk.LEFT)
        ttk.Radiobutton(rb_frame, text="Rate Diff", variable=rate_type, value="diff", command=on_rate_type_change).pack(side=tk.LEFT)

        rate_label = ttk.Label(frm, text="Rate Difference (rate_diff)")
        rate_label.grid(column=0, row=4, sticky=tk.W)
        ttk.Entry(frm, textvariable=rate_var, width=20).grid(column=1, row=4, sticky=tk.E)

        # buttons
        btn_frame = ttk.Frame(frm)
        btn_frame.grid(column=0, row=5, columnspan=2, pady=(10, 6))
        ttk.Button(btn_frame, text="Calculate", command=calculate).pack(side=tk.LEFT, padx=(0, 8))
        ttk.Button(btn_frame, text="Clear", command=clear).pack(side=tk.LEFT)

        sep = ttk.Separator(frm, orient=tk.HORIZONTAL)
        sep.grid(column=0, row=6, columnspan=2, sticky=(tk.E, tk.W), pady=8)

        # results
        ttk.Label(frm, text="Base Amount:").grid(column=0, row=7, sticky=tk.W)
        amount_val = ttk.Label(frm, text="-")
        amount_val.grid(column=1, row=7, sticky=tk.E)

        ttk.Label(frm, text="Gone Rate:").grid(column=0, row=8, sticky=tk.W)
        gone_rate_val = ttk.Label(frm, text="-")
        gone_rate_val.grid(column=1, row=8, sticky=tk.E)

        ttk.Label(frm, text="Stay Total:").grid(column=0, row=9, sticky=tk.W)
        stay_total_val = ttk.Label(frm, text="-")
        stay_total_val.grid(column=1, row=9, sticky=tk.E)

        ttk.Label(frm, text="Gone Total:").grid(column=0, row=10, sticky=tk.W)
        gone_total_val = ttk.Label(frm, text="-")
        gone_total_val.grid(column=1, row=10, sticky=tk.E)

        ttk.Label(frm, text="Grand Total:").grid(column=0, row=11, sticky=tk.W)
        grand_total_val = ttk.Label(frm, text="-")
        grand_total_val.grid(column=1, row=11, sticky=tk.E)

        # small padding for all children
        for child in frm.winfo_children():
            try:
                child.grid_configure(padx=6, pady=4)
            except Exception:
                pass

        on_rate_type_change()
        root.mainloop()

    except Exception as gui_error:
        # Tkinter failed to initialize (common on some macOS setups). Provide a
        # clear message and fall back to a terminal-based input mode so the
        # tool remains usable.
        print("Tkinter GUI unavailable:", gui_error)
        print()
        print("Falling back to terminal mode. You can still run calculations here.")

        def prompt(prompt_text, default=None):
            if default is None:
                inp = input(f"{prompt_text}: ")
            else:
                inp = input(f"{prompt_text} [{default}]: ")
                if inp.strip() == "":
                    inp = str(default)
            return inp

        try:
            a = D(prompt("Base amount", "20"))
            stays = int(prompt("Number of stay", "21"))
            gone = int(prompt("Number of gone", "37"))
            rt = prompt("Rate type (amount/diff)", "diff").strip().lower()
            r_val = prompt("Rate value", "2.6")

            if rt == "amount":
                result = tong_tin_calculation(amount=a, number_of_stay=stays, number_of_gone=gone, rate_amount=D(r_val))
            else:
                result = tong_tin_calculation(amount=a, number_of_stay=stays, number_of_gone=gone, rate_diff=D(r_val))

            print("=== Tong Tin Result ===")
            print(f"Base Amount : {result['amount']}")
            print(f"Gone Rate   : {result['gone_rate']}")
            print(f"Stay Total  : {result['stay_total']}")
            print(f"Gone Total  : {result['gone_total']}")
            print(f"Grand Total : {result['grand_total']}")
        except Exception as e:
            print("Error during terminal calculation:", e)

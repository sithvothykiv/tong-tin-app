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
    rate
):
    """
    Calculate totals.

    Parameters:
      amount: base amount per stay (Decimal or numeric)
      number_of_stay: integer
      number_of_gone: integer
      rate: the per-unit rate for gone persons (user provides this)

    Returns a dict with:
      amount, rate, stay_total, gone_total, total, net_total
      where total = stay_total + gone_total
      and net_total = total - amount  # total minus base amount
    """
    amount = D(amount)

    if rate is None:
        raise ValueError("rate must be provided")
    rate = D(amount - rate)

    stay_total = money(D(number_of_stay) * rate)
    gone_total = money(D(number_of_gone) * amount)

    total = money(stay_total + gone_total)
    net_total = money(total - amount)

    remaining_amount = money(amount*number_of_stay)
    balance = money(net_total-remaining_amount)
    

    return {
        "amount": money(amount),
        "rate": money(rate),
        "stay_total": stay_total,
        "gone_total": gone_total,
        "total": total,
        "net_total": net_total,
        "remaining_to_repayment": remaining_amount,
        "balance": balance,
    }

# -------------------------
# Simple Tkinter UI
# -------------------------
if __name__ == "__main__":
    # Use PyQt5 for a small, clean GUI. If PyQt5 is missing, show a helpful message.
    # Prefer PyQt6, fall back to PyQt5. If neither is installed, print install hints.
    try:
        from PyQt6 import QtWidgets  # type: ignore
        from PyQt6.QtWidgets import (
            QApplication, QWidget, QLabel, QLineEdit, QRadioButton,
            QPushButton, QGridLayout, QHBoxLayout, QMessageBox
        )
        PYQT_VERSION = 6
    except Exception:
        try:
            from PyQt5 import QtWidgets  # type: ignore
            from PyQt5.QtWidgets import (
                QApplication, QWidget, QLabel, QLineEdit, QRadioButton,
                QPushButton, QGridLayout, QHBoxLayout, QMessageBox
            )
            PYQT_VERSION = 5
        except Exception:
            print("PyQt6 or PyQt5 is required to run the GUI. Install with:")
            print("  python3 -m pip install pyqt6")
            print("or")
            print("  python3 -m pip install pyqt5")
            raise
    import sys

    class MainWindow(QWidget):
        def __init__(self):
            super().__init__()
            self.setWindowTitle("Tong Tin Calculator")
            self.setFixedSize(420, 340)

            layout = QGridLayout()

            # inputs
            layout.addWidget(QLabel("ក្បាល:"), 0, 0)
            self.amount_edit = QLineEdit("20")
            layout.addWidget(self.amount_edit, 0, 1)

            layout.addWidget(QLabel("អិតិ:"), 1, 0)
            self.gone_edit = QLineEdit("")
            layout.addWidget(self.gone_edit, 1, 1)

            layout.addWidget(QLabel("រស់:"), 2, 0)
            self.stay_edit = QLineEdit("")
            layout.addWidget(self.stay_edit, 2, 1)

            # single rate input (user provides the gone rate directly)
            layout.addWidget(QLabel("អត្រាការប្រាក់:"), 3, 0)
            self.rate_edit = QLineEdit("")
            layout.addWidget(self.rate_edit, 3, 1)

            # buttons (make them larger for easier tapping)
            self.calc_btn = QPushButton("គណនា")
            self.calc_btn.clicked.connect(self.calculate)
            # slightly larger primary button
            try:
                self.calc_btn.setMinimumSize(120, 38)
            except Exception:
                pass

            self.clear_btn = QPushButton("លុប")
            self.clear_btn.clicked.connect(self.clear)
            try:
                self.clear_btn.setMinimumSize(90, 38)
            except Exception:
                pass

            btn_box = QHBoxLayout()
            btn_box.addWidget(self.calc_btn)
            btn_box.addWidget(self.clear_btn)
            # place buttons on row 4 so they don't overlap with results
            layout.addLayout(btn_box, 4, 0, 1, 2)

            # results
            layout.addWidget(QLabel("ក្បាល:"), 5, 0)
            self.amount_val = QLabel("-")
            layout.addWidget(self.amount_val, 5, 1)

            layout.addWidget(QLabel("សរុបដេញបាន:"), 6, 0)
            self.total_val = QLabel("-")
            layout.addWidget(self.total_val, 6, 1)

            layout.addWidget(QLabel("សរុបដេញបាន - ក្បាល:"), 7, 0)
            self.net_total_val = QLabel("-")
            layout.addWidget(self.net_total_val, 7, 1)
            
            layout.addWidget(QLabel("សរុបប្រាក់ត្រូវសងត្រលប់:"), 8, 0)

            self.remaining = QLabel(":")
            layout.addWidget(self.remaining, 8, 1)

            layout.addWidget(QLabel("សរុបសមតុល្យទទួលបាន:"), 9, 0)
            self.balance = QLabel(":")
            layout.addWidget(self.balance, 9, 1)

            self.setLayout(layout)

        def calculate(self):
            try:
                a = D(self.amount_edit.text())
                stays = int(self.stay_edit.text())
                gone = int(self.gone_edit.text())
                r_val = self.rate_edit.text()

                if r_val == "":
                    raise ValueError("Provide rate value")
                res = tong_tin_calculation(
                    amount=a,
                    number_of_stay=stays,
                    number_of_gone=gone,
                    rate=D(r_val),
                )

            except Exception as e:
                QMessageBox.critical(self, "Input error", str(e))
                return

            self.amount_val.setText(f"{res['amount']}")
            # self.gone_rate_val.setText(f"{res['rate']}")
            # self.stay_total_val.setText(f"{res['stay_total']}")
            # self.gone_total_val.setText(f"{res['gone_total']}")
            self.total_val.setText(f"{res['total']}")
            self.net_total_val.setText(f"{res['net_total']}")
            self.remaining.setText(f"{res['remaining_to_repayment']} =({self.stay_edit.text()} ថ្ងៃ x {res['amount']} )")
            self.balance.setText(f"{res['balance']}")

        def clear(self):
            self.amount_edit.clear()
            self.stay_edit.clear()
            self.gone_edit.clear()
            self.rate_edit.clear()
            self.amount_val.setText("-")
            # self.gone_rate_val.setText("-")
            # self.stay_total_val.setText("-")
            # self.gone_total_val.setText("-")
            self.total_val.setText("-")
            self.net_total_val.setText("-")

    app = QApplication([])
    win = MainWindow()
    win.show()
    # exec vs exec_ compatibility
    if PYQT_VERSION == 6:
        exit_code = app.exec()
    else:
        exit_code = app.exec_()
    sys.exit(exit_code)

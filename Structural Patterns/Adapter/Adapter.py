class OldPrinter:
    def old_print(self, text):
        print(f"[OLD PRINTER]: {text}")

class NewPrinterInterface:
    def print_text(self, text):
        pass

class PrinterAdapter(NewPrinterInterface):
    def __init__(self, old_printer: OldPrinter):
        self.old_printer = old_printer

    def print_text(self, text):
        self.old_printer.old_print(text)

if __name__ == "__main__":
    old = OldPrinter()
    adapter = PrinterAdapter(old)
    adapter.print_text("Hello!")
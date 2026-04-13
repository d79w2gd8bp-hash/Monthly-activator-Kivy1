import hashlib
import re

from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput

ACTIVATION_SECRET = "BANK-DASHBOARD-2026"


def generate_activation_code(request_code: str, period_key: str) -> str:
    normalized_request = request_code.replace("-", "").upper()
    raw = f"{normalized_request}|{period_key}|{ACTIVATION_SECRET}"
    digest = hashlib.sha256(raw.encode("utf-8")).hexdigest().upper()[8:24]
    return "-".join(digest[i:i + 4] for i in range(0, 16, 4))


def _is_valid_period(period_key: str) -> bool:
    return bool(re.fullmatch(r"\d{4}-(0[1-9]|1[0-2])", period_key))


def _is_valid_request_code(request_code: str) -> bool:
    normalized = request_code.replace("-", "").strip()
    return bool(re.fullmatch(r"[A-Za-z0-9]{16}", normalized))


def _format_request_code_display(request_code: str) -> str:
    normalized = request_code.replace("-", "").upper()
    if len(normalized) != 16:
        return request_code
    return "-".join(normalized[i:i + 4] for i in range(0, 16, 4))


class ActivationCodeLayout(BoxLayout):
    def __init__(self, **kwargs):
        super().__init__(orientation="vertical", spacing=10, padding=20, **kwargs)

        self.add_widget(Label(text="Monthly Activation Code Generator", font_size=22, size_hint_y=None, height=40))
        self.add_widget(Label(text="For Bank Transaction Record Program", size_hint_y=None, height=30))

        self.period_input = TextInput(hint_text="Period (YYYY-MM), e.g., 2026-04", multiline=False, size_hint_y=None, height=42)
        self.request_input = TextInput(hint_text="Request Code (XXXX-XXXX-XXXX-XXXX)", multiline=False, size_hint_y=None, height=42)
        self.output_input = TextInput(hint_text="Activation Code", multiline=False, readonly=True, size_hint_y=None, height=42)

        self.message_label = Label(text="", size_hint_y=None, height=30)
        self.formatted_label = Label(text="", size_hint_y=None, height=30)

        button_row = BoxLayout(orientation="horizontal", spacing=10, size_hint_y=None, height=44)
        generate_button = Button(text="Generate")
        clear_button = Button(text="Clear")

        generate_button.bind(on_press=self.on_generate)
        clear_button.bind(on_press=self.on_clear)

        button_row.add_widget(generate_button)
        button_row.add_widget(clear_button)

        self.add_widget(self.period_input)
        self.add_widget(self.request_input)
        self.add_widget(button_row)
        self.add_widget(self.output_input)
        self.add_widget(self.message_label)
        self.add_widget(self.formatted_label)

    def on_generate(self, _instance) -> None:
        period_value = self.period_input.text.strip()
        request_value = self.request_input.text.strip().upper()

        if not period_value or not request_value:
            self.message_label.text = "Please fill Period and Request Code."
            self.output_input.text = ""
            self.formatted_label.text = ""
            return

        if not _is_valid_period(period_value):
            self.message_label.text = "Period must be in YYYY-MM format (e.g., 2026-04)."
            self.output_input.text = ""
            self.formatted_label.text = ""
            return

        if not _is_valid_request_code(request_value):
            self.message_label.text = "Request Code must contain exactly 16 letters/numbers."
            self.output_input.text = ""
            self.formatted_label.text = ""
            return

        activation_code = generate_activation_code(request_value, period_value)
        self.output_input.text = activation_code
        self.message_label.text = "Activation code generated successfully."
        self.formatted_label.text = f"Formatted Request Code: {_format_request_code_display(request_value)}"

    def on_clear(self, _instance) -> None:
        self.period_input.text = ""
        self.request_input.text = ""
        self.output_input.text = ""
        self.message_label.text = ""
        self.formatted_label.text = ""


class ActivationCodeApp(App):
    def build(self):
        self.title = "Activation Code Generator"
        return ActivationCodeLayout()


if __name__ == "__main__":
    ActivationCodeApp().run()

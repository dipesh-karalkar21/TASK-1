import reflex as rx
from rxconfig import config


class State(rx.State):
    """The app state."""
    @rx.event
    def log(self):
        return rx.redirect("/login")
    
    @rx.event
    def dash(self):
        return rx.redirect("/dashboard")

def left_bar():
    return rx.box(
        rx.vstack(
            rx.hstack(
                rx.image(src="images.png", height="30px", width="30px", margin="10px", margin_left="20px"), 
                rx.text("SNSS ERP", weight="bold", padding_top="10px", size="5"),
                height="30px", margin="10px", padding="10px"
            ),
            rx.button(rx.image(src="images.png", height="20px", width="20px",justify="start"), rx.text("Dashboad", justify="start"),width="100%", height="40px", variant="soft", margin_top="50px"),
            rx.foreach(rx.Var.range(12),
                       lambda i: rx.button(f"Module {i+1}",width="100%", height="40px", variant="soft", justify="start"),),
            rx.button(rx.image(src="logout.jpg", height="20px", width="20px",justify="start"), rx.text("Logout"),width="100%", height="40px", variant="soft", margin_top="90px", on_click=State.log),
            rx.hstack(
                rx.avatar(fallback="SS", radius="full"),
                rx.text("developer"),
                margin_top="10px",
            ),
            spacing="0"
        ),
        width="279px",
        height="58px",
        align="start",
        padding="10px"
    )

def login_page():
    return rx.flex(
        rx.box(
            rx.vstack(
                rx.image(src="logo.png", alt="Logo"),
                rx.text("Welcome to SNSS Global Services", weight="bold", size="9", align="center", color_scheme="brown", high_contrast=True),
                rx.text("Enterprise Resource Planning System", color_scheme="brown", high_contrast=True),
                rx.button(rx.image(src="g-logo.png", width="20px", height="20px", padding_right="2px"), rx.text("Continue with google"), margin="3em", width="100%",height="52px", variant="soft", on_click=State.dash),
                rx.text("Application under development", color_scheme="brown", high_contrast=True),
                align="center"
            ),
            border_radius="10px",
            width="450px",
            height="100%",
            padding="50px",
            background_color="white",
            variant="hard"
        ),
        justify="center", margin="5em"
    )


def index():
    return left_bar()

app = rx.App(theme=rx.theme(appearance="light"))
app.add_page(login_page, route="/login")
app.add_page(index, route="/dashboard")
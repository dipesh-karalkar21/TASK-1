"""Welcome to Reflex! This file outlines the steps to create a basic app."""

import reflex as rx

from rxconfig import config


class ArrState(rx.State):
    leftTabs = {
        'mod0' : [1,2,3,4,5,6,7,8,9,10,11,12],
        'mod1':[1,2,3],
        'mod2':[1,2,3],
        'mod3':[1,2,3],
        'mod4':[1,2,3],
        'mod5':[1,2,3],
        'mod6':[1,2,3],
        'mod7':[1,2,3],
        'mod8':[1,2,3],
        'mod9':[1,2,3],
        'mod10':[1,2,3],
        'mod11':[1,2,3],
        'mod12':[1,2,3]
    }
    focusTab = '1'
    isDash = focusTab == '0'
    tab = 'tab1'
    
    @rx.event
    def changeMod(self,i :str):
        self.focusTab = f'{i}'
        if i =='0':
            self.isDash = True
        else:
            self.isDash = False
    
    @rx.event
    def log(self):
        return rx.redirect("/login")

    @rx.event
    def dash(self):
        return rx.redirect("/dashboard")


def getTabTrigs(n : int):
    return rx.tabs.trigger(f'Sub-Module {n}',value=f'tab{n}',style={'fontSize':'20px'},color_scheme='indigo'),

def getContent(n:int):
    return rx.tabs.content(
        rx.vstack(
            rx.icon('file-text',size=80,color='gray'),
            rx.text(f'Sub-Module {n}',color='#424242',style={'fontWeight':'bold','fontSize':'28px'}),
            rx.cond(
                ArrState.isDash,
                rx.text(f'This is sub-module {n} of Dashboard',color='gray',style={'fontSize':'20px'}),
                rx.text(f'This is sub-module {n} of Module {ArrState.focusTab}',color='gray',style={'fontSize':'20px'}),
            ),
            justify='center',
            width = '100%',
            height = '100%',
            align='center',
            spacing='2',
            padding = '17%',
        ),
        value=f'tab{n}',
        height='100%',
    ),

def login_page():
    return rx.flex(
        rx.box(
            rx.vstack(
                rx.image(src="logo.png", alt="Logo"),
                rx.text("Welcome to SNSS Global Services", weight="bold", size="9", align="center", color_scheme="brown", high_contrast=True),
                rx.text("Enterprise Resource Planning System", color_scheme="brown", high_contrast=True),
                rx.button(rx.image(src="g-logo.png", width="20px", height="20px", padding_right="2px"), rx.text("Continue with google"), margin="3em", width="100%",height="52px", variant="soft", on_click=ArrState.dash),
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

def index() -> rx.Component:
    # Welcome Page (Index)
    return rx.hstack(
        rx.box(
            rx.vstack(
                rx.hstack(
                    rx.image(src="images.png", height="30px", width="30px", margin="10px", margin_left="20px"), 
                    rx.text("SNSS ERP", weight="bold", padding_top="10px", size="5"),
                    height="30px", margin="10px", padding="10px"
                ),
                rx.button(rx.image(src="images.png", height="20px", width="20px",justify="start"), rx.text("Dashboad", justify="start"),width="100%", height="40px", variant="soft", margin_top="50px",margin_bottom='10px',on_click=ArrState.changeMod('0')),
                rx.foreach(rx.Var.range(1,13),
                        lambda i: rx.button(f"Module {i}",width="100%", height="40px", variant="soft", justify="start",margin_bottom = '10px',on_click=ArrState.changeMod(f'{i}')),
                ),
                rx.button(rx.image(src="logout.jpg", height="20px", width="20px",justify="start"), rx.text("Logout"),width="100%", height="40px", variant="soft", margin_top="90px",margin_bottom ='10px', on_click=ArrState.log),
                rx.hstack(
                    rx.avatar(fallback="SS", radius="full"),
                    rx.text("developer"),
                    margin_top="10px",
                ),
                spacing="0"
            ),
            width="15vw",
            height="100%",
            align="start",
            padding="10px",
            style={'borderRight':'1px solid grey'}
        ),
        rx.tabs.root(
            rx.tabs.list(
                rx.foreach(ArrState.leftTabs[f'mod{ArrState.focusTab}'],getTabTrigs),                    
                style={'boxShadow':'inset 0 -1px 0 0 #a1a1a1','overflowX':'auto'}
            ),
            rx.foreach(ArrState.leftTabs[f'mod{ArrState.focusTab}'],getContent),
            default_value='tab1',
            padding = '30px',
            style={'height':'100%','width':'84vw'}
        ),
        style={'height':'100%'}
    )



app = rx.App(theme=rx.theme(appearance='light',has_background=True, radius="large"))
app.add_page(index,route='/dashboard')
app.add_page(login_page, route="/login")


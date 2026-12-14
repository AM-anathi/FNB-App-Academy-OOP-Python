
import flet as ft 
#creating a login page
from pages.login import login_page 
def main(page: ft.Page):

    page.vertical_alignment = ft.MainAxisAlignment.CENTER # align things vertically 
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER # align things hortizontally 
    
  #taking in the page
    page.add(login_page(page))

if __name__ == "__main__":
    ft.run(main)
  
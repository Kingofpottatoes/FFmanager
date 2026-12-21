import subprocess
from urllib.parse import urlencode
from core.hyprland import (
    first_unoccupied,
    occupied_ws,
    window_addresses,
    get_new_window_address,
    move_window
)
def build_marker(name,urls):
    marked_url="about:blank#ffmanager&"+urlencode([("theme",name)]+[("url",urls[i]) for i in range(len(urls))])
    return marked_url
def launch_firefox(url):
    subprocess.Popen(["firefox","--new-window",url],stdin=subprocess.DEVNULL,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL,start_new_session=True)



def open_new_window(themes_path,name="",supplementary_urls=None,workspace_destination=None,special=True):
    if supplementary_urls==None:
        supplementary_urls=[]
    if workspace_destination==None:
        target_ws="special:"+str(first_unoccupied(1,occupied_ws(True),99))
    elif special :
        target_ws="special:"+workspace_destination
    else:
        target_ws=workspace_destination
    currents_windows=window_addresses()
    if name!="":
        marker=build_marker(name,supplementary_urls)
    else:
        marker=build_marker("Unnamed",supplementary_urls)
    launch_firefox(marker)
    address_firefox=get_new_window_address(currents_windows,5)
    move_window(address_firefox[0],target_ws)
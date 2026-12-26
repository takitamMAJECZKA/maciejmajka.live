"""Run the upstream Blender add-on's command dispatcher in-process, without a listening socket."""
import sys, os
sys.path.insert(0,os.path.dirname(__file__))
from blender_mcp import BlenderMCPServer
server=BlenderMCPServer()
def command(kind,**params):
    result=server.execute_command(dict(type=kind,params=params))
    if result['status']!='success':raise RuntimeError(result)
    return result['result']
print(command('get_scene_info'))
if 'probe' not in sys.argv:
    print(command('execute_code',code="import runpy; runpy.run_path('models.py')"))
    print(command('get_scene_info'))

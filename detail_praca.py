"""Checkout print atlas packed offline so scene builds require no network.
Source paths relative to https://cdn.zabka.pl/wp-content/uploads/
"""
shop_regions = {
    "meal": (0, 0, 512, 240),  # 2026/12/28134959/HD-COLA-1.png
    "coffee": (0, 242, 512, 402),  # 2026/01/14120713/Banner-g%E2%94%BCeo%E2%95%A0uwny-OCo-generyczny-o-kawie_1920x600_desktop-1-scaled-1.jpg
    "shop": (0, 404, 164, 616),  # 2025/12/31113632/ZABKA-Statyk-Tylko-w-Zabka-mobile-544-x-700-px_-1.jpg
    "food": (166, 404, 330, 616),  # 2026/05/17223700/porcja-dobrego-mobile.jpg
    "bake": (332, 404, 420, 536),  # 2024/11/10110202/bake-rolls-1szt.png
    "beans": (422, 404, 510, 580),  # 2024/07/02120639/12007886-zabka-packshot-sturbacks-wb-pike-place-medium-roast-200g.png
    "purple": (332, 582, 510, 624),  # 2024/07/28111256/milka.png
    "blue": (0, 628, 248, 681),  # 2026/07/28221201/grzeski.png
    "orange": (250, 628, 510, 682),  # 2026/07/28221201/grzeski.png
    "fries": (0, 684, 512, 924),  # 2026/12/28135011/hotdogfrytki.png
    # Photo details, https://profitvision.pl/wp-content/uploads/2025/07/Raport-roczny-Zabka-Group-2024.pdf#page=18
    "shelf": (0,928,511,966), "oven": (0,970,140,986),
}
def checkout_graphics():
    # Keep authored UVs separate from the architecture's metre-scale box projection.
    group = b.data.objects.new('Checkout graphics', None)
    s.collection.objects.link(group)
    path = os.path.abspath('tools/zabka-print.jpg')
    atlas = b.data.images.load(path)
    atlas.pack()
    for lit, color in [(False, 'fffefa'), (True, 'fefffc')]:
        tree = mat(color, 0, .28 if lit else .43).node_tree
        image = tree.nodes.new('ShaderNodeTexImage')
        image.image = atlas
        inputs = tree.nodes['Principled BSDF'].inputs
        tree.links.new(image.outputs['Color'], inputs['Base Color'])
        if lit:
            tree.links.new(image.outputs['Color'], inputs['Emission Color'])
            inputs['Emission Strength'].default_value = .52
        for name, emissive, rows in shop_prints:
            if lit != emissive:
                continue
            obj = grid(rows, color)
            obj.parent = group
            obj.name = name
            data = obj.data
            uv = data.uv_layers.new()
            left, top, right, bottom = shop_regions[name]
            for i, loop in enumerate(data.loops):
                row, col = divmod(loop.vertex_index, len(rows[0]))
                u = col / (len(rows[0])-1)
                v = row / (len(rows)-1)
                uv.data[i].uv = ((left+1+u*(right-left-2))/atlas.size[0],
                                 1-(bottom-1-v*(bottom-top-2))/atlas.size[1])

checkout_graphics()

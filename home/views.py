from django.shortcuts import render


# 🔥 Default Home (Heatblast)
def heatblast(request):
    return render(request, 'base.html', {
        'bg_video': 'heatblast.mp4',
        'alien_img': 'heatblast.jpg',
        'title': 'Heatblast🔥',
        'info': 'Heatblast can control fire and shoot powerful flames.'
    })


# 💎 Diamondhead
def diamond(request):
    return render(request, 'base.html', {
        'bg_video': 'diamondhead.mp4',
        'alien_img': 'Diamondhead.jpg',
        'title': 'Diamondhead💎',
        'info': 'Diamondhead creates crystal weapons and shields.'
    })

# ⚡ XLR8
def xlr8(request):
    return render(request, 'base.html', {
        'bg_video': 'xlr8.mp4',
        'alien_img': 'xlr8.jpg',
        'title': 'XLR8⚡',
        'info': 'XLR8 runs at super speed faster than lightning.'
    })


# 💪 Four Arms
def fourarms(request):
    return render(request, 'base.html', {
        'bg_video': 'fourarms.mp4',
        'alien_img': 'fourarms.jpg',
        'title': 'Four Arms💪',
        'info': 'Four Arms has incredible strength and can lift massive objects.'
    })


# 🟢 Upgrade
def upgrade(request):
    return render(request, 'base.html', {
        'bg_video': 'upgrade.mp4',
        'alien_img': 'upgrade.jpg',
        'title': 'Upgrade 🤖',
        'info': 'Upgrade can merge with machines and enhance technology.'
    })


# 👻 Ghostfreak
def ghostfreak(request):
    return render(request, 'base.html', {
        'bg_video': 'ghostfreak.mp4',
        'alien_img': 'ghostfreak.jpg',
        'title': 'Ghostfreak 👻',
        'info': 'Ghostfreak can become invisible and pass through walls.'
    })


# 🦖 Humungousaur
def humungousaur(request):
    return render(request, 'base.html', {
        'bg_video': 'humungousaur.mp4',
        'alien_img': 'humungousaur.jpg',
        'title': 'Humungousaur 🦖',
        'info': 'Humungousaur can grow to massive size and has immense strength.'
    })

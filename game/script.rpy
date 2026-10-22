image bg forest_parallax:
    # 1. Sky
    contains:
        "images/sky.png"

    # 2. Hills
    contains:
        "images/Hills.png"
        yalign 0.5

    # 3. Background Trees (Moving)
    contains:
        "images/tree_cluster_background1.png"
        yalign 0.5
        

    # 4. Midground Trees
    contains:
        "images/tree_cluster_midground1.png"
        yalign 0.5

    # 5. Ground (Anchored to bottom)
    contains:
        "images/Ground.png"
        yalign 1.1

    # 6. Foliage (Anchored to bottom)
    contains:
        "images/foliage_cluster_foreground1.png"
        yalign 1.0

    # 7. Foreground Trees (Anchored to bottom)
    contains:
        "images/tree_cluster_foreground1.png"
        yalign 0.5

label start:
    stop music 
    #$ renpy.pause(5.0, hard=True)
    play music "audio/Classicals.de - Schubert - Erlkönig - Op. 1, D. 328 - Arranged for Piano by Liszt.mp3"
    scene bg forest_parallax with Dissolve(10.0)
    "The parallax forest background is now fully assembled and animated!"

    return

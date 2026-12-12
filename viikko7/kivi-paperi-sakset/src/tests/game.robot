*** Settings ***
Resource    resource.robot
Suite Setup       Start Web Server And Open Browser
Suite Teardown    Close Browser And Stop Web Server
Test Setup        Open Game Page

*** Test Cases ***
Player Can Play Against Basic AI
    Start Game    ai
    Get Text    id=game-name    ==    Ihminen vastaan tekoäly
    Get Text    id=player-score    ==    0
    Get Text    id=opponent-score    ==    0
    Click    css=[data-move="k"]
    Get Text    id=player-score    ==    0
    Get Text    id=opponent-score    ==    1
    Get Text    id=rounds    contains    Kivi
    Get Text    id=rounds    contains    Paperi
    Get Text    id=notice    contains    Vastustaja voitti kierroksen

Player Can Play Against Improved AI
    Start Game    smart-ai
    Get Text    id=game-name    ==    Ihminen vastaan parannettu tekoäly
    Click    css=[data-move="k"]
    Get Text    id=draws    ==    Tasapelit: 1
    Get Text    id=rounds    contains    Tasapeli

Two Players Can Play Against Each Other
    Start Game    pvp
    Get Text    id=opponent-name    ==    Toinen pelaaja
    Select Options By    id=opponent-move    value    s
    Click    css=[data-move="k"]
    Get Text    id=player-score    ==    1
    Get Text    id=opponent-score    ==    0
    Get Text    id=notice    contains    Voitit kierroksen

Starting A New Game Resets The Score
    Start Game    pvp
    Select Options By    id=opponent-move    value    p
    Click    css=[data-move="k"]
    Get Text    id=player-score    ==    0
    Click    id=start
    Get Text    id=player-score    ==    0
    Get Text    id=opponent-score    ==    0
    Get Text    id=draws    ==    Tasapelit: 0

Game Ends When A Player Wins Five Rounds
    Start Game    pvp
    Select Options By    id=opponent-move    value    p
    Click    css=[data-move="s"]
    Select Options By    id=opponent-move    value    p
    Click    css=[data-move="s"]
    Select Options By    id=opponent-move    value    p
    Click    css=[data-move="s"]
    Select Options By    id=opponent-move    value    p
    Click    css=[data-move="s"]
    Select Options By    id=opponent-move    value    p
    Click    css=[data-move="s"]
    Get Text    id=player-score    ==    5
    Get Text    id=game-over    contains    Sinä voitit pelin 5 voitolla!
    Get Property    css=[data-move="s"]    disabled    ==    ${TRUE}

Player Can Choose The Winning Score
    Start Game    pvp    2
    Get Text    id=target-badge    ==    Ensimmäisenä 2 voittoon
    Select Options By    id=opponent-move    value    p
    Click    css=[data-move="s"]
    Select Options By    id=opponent-move    value    p
    Click    css=[data-move="s"]
    Get Text    id=player-score    ==    2
    Get Text    id=game-over    contains    Sinä voitit pelin 2 voitolla!
    Get Property    css=[data-move="s"]    disabled    ==    ${TRUE}

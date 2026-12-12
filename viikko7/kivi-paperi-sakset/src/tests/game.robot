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

Default Winning Score Ends At Five With A Two Point Lead
    Start Game    pvp
    Get Text    id=target-badge    ==    Ensimmäisenä 5 voittoon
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
    Start Game    pvp    3
    Get Text    id=target-badge    ==    Ensimmäisenä 3 voittoon
    Play Round    s    p
    Play Round    k    p
    Play Round    s    p
    Play Round    s    p
    Get Text    id=player-score    ==    3
    Get Text    id=opponent-score    ==    1
    Get Text    id=game-over    contains    Sinä voitit pelin 3 voitolla!
    Get Property    css=[data-move="s"]    disabled    ==    ${TRUE}

Reaching Winning Score Without A Two Point Lead Does Not End Game
    Start Game    pvp    3
    Play Round    s    p
    Play Round    k    p
    Play Round    s    p
    Play Round    k    p
    Play Round    s    p
    Get Text    id=player-score    ==    3
    Get Text    id=opponent-score    ==    2
    Get Property    id=game-over    hidden    ==    ${TRUE}
    Get Property    css=[data-move="s"]    disabled    ==    ${FALSE}
    Play Round    k    p
    Get Text    id=player-score    ==    3
    Get Text    id=opponent-score    ==    3
    Play Round    s    p
    Play Round    s    p
    Get Text    id=player-score    ==    5
    Get Text    id=opponent-score    ==    3
    Get Text    id=game-over    contains    Sinä voitit pelin 3 voitolla!

Opponent Can Win At The Selected Score
    Start Game    pvp    3
    Play Round    s    p
    Play Round    k    p
    Play Round    k    p
    Play Round    k    p
    Get Text    id=player-score    ==    1
    Get Text    id=opponent-score    ==    3
    Get Text    id=game-over    contains    Vastustaja voitti pelin 3 voitolla!
    Get Property    css=[data-move="k"]    disabled    ==    ${TRUE}

Winning Score Below Minimum Is Rejected
    Start Game    pvp    3
    Fill Text    id=target    2
    Click    id=start
    Get Text    id=notice    ==    Voittorajan pitää olla vähintään 3 kokonaisvoittoa.
    Get Text    id=game-name    ==    Ihminen vastaan ihminen
    Get Text    id=player-score    ==    0

Fractional Winning Score Is Rejected
    Start Game    ai    3
    Fill Text    id=target    3.5
    Click    id=start
    Get Text    id=notice    ==    Voittorajan pitää olla vähintään 3 kokonaisvoittoa.
    Get Text    id=game-name    ==    Ihminen vastaan tekoäly
    Get Text    id=player-score    ==    0

Command Line Game Uses Selected Score And Two Point Lead
    ${output}=    Run CLI Game    a    3    s    p    s    p    s    p    q
    Should Contain    ${output}    Pelitilanne: 3 - 0
    Should Contain    ${output}    Ensimmäinen pelaaja voitti!

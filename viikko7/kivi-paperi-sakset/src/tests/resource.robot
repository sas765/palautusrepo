*** Settings ***
Library          Browser
Library          WebServerLibrary.py

*** Variables ***
${BASE_URL}       http://127.0.0.1:8765
${HEADLESS}       true

*** Keywords ***
Start Web Server And Open Browser
    Start Web Server
    New Browser    chromium    headless=${HEADLESS}
    New Context
    New Page    ${BASE_URL}

Close Browser And Stop Web Server
    Close Browser
    Stop Web Server

Open Game Page
    Go To    ${BASE_URL}
    Wait For Elements State    id=start    visible

Start Game
    [Arguments]    ${mode}
    ...    ${target}=5
    Select Options By    id=mode    value    ${mode}
    Fill Text    id=target    ${target}
    Click    id=start
    Wait For Elements State    id=player-score    visible

Play Round
    [Arguments]    ${player_move}    ${opponent_move}
    Select Options By    id=opponent-move    value    ${opponent_move}
    Click    css=[data-move="${player_move}"]

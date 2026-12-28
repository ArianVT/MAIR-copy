# Classification project

_2024-2025 1-GS Methods in AI research (INFOMAIR)_


| Student | Student No. |
| :-- | :-- |
| Bjarne Daems  | 6138748 |
| Jagoda Rutkowska  | 4472551 |
| Arian van Tilburg  | 9796923 |
| Gaynora van Dommelen | 6717659 |

<details>
    <summary>
        Project description
    </summary>
    Group project for the course: <i>'Introduction to Methods in AI'</i>. The project focuses on designing, implementing, evaluating and writing about a restaurant recommendations dialog system using various methods from AI, such as domain modeling, text classification using machine learning and user experience testing. 
</details>

<a id="0"></a>
## Contents [▼](#1)

1. [Project Structure](#1)
2. [Setting up environment](#2)
3. [User prompt](#3)

<a id="1"></a>
## Project Structure [▲](#0)[▼](#2)

The project takes on the following structure:

```
code
│   .gitignore
│   docker-compose.yml
│   Dockerfile
│   main.py
│   pipeline_baseline_1.py
│   pipeline_baseline_2.py
│   pipeline_ml.py
│   README.md 
│   requirements.txt
│
├───data ................. storage of data
│   
├───media
│   ├───fig .............. images used in the documentation
│   └───gif .............. gif images used in the README
│
├───models ............... storage of models
│   ├───baselines
│   └───improved_models
│
├───reports 
│   ├───docs ............. interim reports and notes of project
│   └───evals ............ classification reports of trained models
│
└───src
    ├───data ............. scripts for retrieving, cleaning and prepping data
    ├───dialog_manager ... scripts for the CLI for the dialog manager
    │   └───states ....... scripts for the transitioning between states
    ├───modelling ........ scripts for training, predicting and evaluating models
    └───utils ............ scripts used for CLI, file actions and storing objects
```

### Dialog Manager

The dialog manager can be roughly described using the following UML in [dialog-manager-uml](media/fig/dialog-manager-uml.drawio.svg)

#### FSM

The basic setup consists of the `Manager`, `State` and `Transition` which together can be used to create a FSM which transitions based on a user utterance. 

The `Transition` is a `NamedTuple` where a `States` and it's next `States` are stored besides the function that should be called during that transition to generate a system response.

#### Implementation of dialog manager

The `DialogManager` is an extension of the basic `Manager` class. It sets up the graph: [dialog-manager-graph](media/fig/dialog-manager-graph.drawio.png)

To easily control and retrieve the states another datatype has been created: `States`, not to be confused with `State`. The datatype `States` is an enumeration used to search, compare and retrieve a `State`, allows for easy indexing and makes it easier to recognize the states used in the diagram. The different states and their transition logic have been stored in the directory: [states](src/dialog_manager/states/). 

Other datatypes that were used to easily recognize indexing on tuples and lists were: `Keyword`, `MatchType` and `Keyword2MatchType`.

<a id="2"></a>
## Setting up environment [▲](#1)[▼](#3)

Depending on your own preferences there are 2 ways to work on the code or run the code within this repository:

- Use own environment
- Use Docker

> [!TIP]
> To not download every package and prevent problems with differing OSs and package versions one could choose to use an isolated environment like Docker.

1. Use own environment

> There may be no issues with different package versions, but if there are then install the requirements.txt as follows:
>
> `pip install -r requirements.txt`
>
> The python version used in the docker image is 3.12.

2. Use Docker

_Assuming you have already installed Docker and started up the Docker daeomon (for Windows aka the Docker Desktop)_

> 1. Build an image from the Dockerfile
> ```sh
> docker build -t <image_name> .
> ```
>
> 2. Setup and run the container with interactive shell and volume mount to keep changes after closing the container.
> ```sh
> # Windows 
> docker run --name <container_name> -it -v ${pwd}:/code <image_name> /bin/bash
> 
> # Linux
> docker run --name <container_name> -it -v $(pwd):/code <image_name> /bin/bash
> ```
> or use the docker-compose shortcut:
> ```sh
> docker-compose run app bash
> ```
> 3. Stop the services
> ```sh
> docker-compose stop
> ```

<a id="3"></a>
## User Prompt [▲](#2)

_(Assuming that you have already completed the steps explained in [Setting up environment](#2))_

### _Evaluate models_

![menu-eval-interaction](media/gif/eval-interaction.gif)

1. Upon running the script with: `python main.py`, the user will be faced with a welcome banner after which they will be asked what they wish to do: ![welcome-banner](media/fig/welcome-banner-start-menu.png)
To evaluate the models, press <kbd>ENTER</kbd>.
1. Thereafter, a menu showcases the different kinds of models which evaluations can be viewed: <br><img src="media/fig/eval-model-kind.png" width=40%>  
   Use the arrow keys: <kbd>&#8593;</kbd> and <kbd>&#8595;</kbd>, to navigate the menu. Press <kbd>ENTER</kbd> to select the model kind. 
The baselines contains 2 possibilities: 
   - Baseline 1: ~ assigns the most frequently appearing dialog act in the dataset: _inform_, to each utterance.
   - Baseline 2: ~ uses a rule-based approach to assign a dialog act to each utterance.  
  
    The 'Improved models with raw data' use, as the name suggests, the raw uncleaned data. While the 'Improved models with clean data' use cleaned and deduplicated data. For both the improved models with raw and clean data, there were 2 types of classification models trained:
    <br><img src="media/fig/eval-model-type.png" width=40%>  
    After choosing either one of the classification models, another menu appears:
    <br><img src="media/fig/eval-bow.png" width=30%>  
    This is because for both the classification models, 3 types of BOW transformation models were used:  
    1. BOW (_**unigrams**_): ~ creates features based on unigram words.
    2. BOW (_**unigrams or bigrams**_): ~ creates features based on unigram or bigram words.
    3. BOW (_**bigrams**_): ~ creates features based on bigram words.


> [!NOTE]  
> A more detailed explanation on each of the metrics used to evaluate models, the model's scores as well as a comparison between all models is given in [report](reports/docs/1a.md).

### _Evaluate difficult cases_

![eval-difficult-cases](media/gif/difficult-cases.gif)

### _Dialog Manager_


![dialog-manager-interaction](media/gif/dialog_manager.gif)

1. Upon running the script with: `python main.py`, the user will be faced with a welcome banner after which they will be asked what they wish to do: ![welcome-banner](media/fig/welcome-banner-start-menu.png)
To use the dialog manager use the <kbd>&#8595;</kbd> arrow to move to `Use the dialog system`, then press <kbd>ENTER</kbd>.

{
 "cells": [
  {
   "cell_type": "code",
   "execution_count": 1,
   "id": "886c144c-6d63-4ae6-9b5c-2fd6cfb08996",
   "metadata": {},
   "outputs": [
    {
     "name": "stderr",
     "output_type": "stream",
     "text": [
      "2026-12-29 22:11:06.129 WARNING streamlit.runtime.scriptrunner_utils.script_run_context: Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-12-29 22:11:07.054 \n",
      "  \u001b[33m\u001b[1mWarning:\u001b[0m to view this Streamlit app on a browser, run it with the following\n",
      "  command:\n",
      "\n",
      "    streamlit run C:\\Users\\excel\\anaconda3\\Lib\\site-packages\\ipykernel_launcher.py [ARGUMENTS]\n",
      "2026-12-29 22:11:07.058 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-12-29 22:11:07.062 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-12-29 22:11:07.063 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-12-29 22:11:07.064 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-12-29 22:11:07.065 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-12-29 22:11:07.065 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-12-29 22:11:07.067 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-12-29 22:11:07.069 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-12-29 22:11:07.071 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-12-29 22:11:07.076 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-12-29 22:11:07.078 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-12-29 22:11:07.080 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-12-29 22:11:07.084 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-12-29 22:11:07.085 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-12-29 22:11:07.086 Session state does not function when running a script without `streamlit run`\n",
      "2026-12-29 22:11:07.087 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-12-29 22:11:07.087 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-12-29 22:11:07.094 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-12-29 22:11:07.096 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-12-29 22:11:08.308 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-12-29 22:11:08.309 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-12-29 22:11:08.310 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-12-29 22:11:08.311 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-12-29 22:11:08.312 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-12-29 22:11:08.313 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-12-29 22:11:08.315 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n"
     ]
    }
   ],
   "source": [
    "import streamlit as st\n",
    "import pandas as pd\n",
    "import numpy as np\n",
    "\n",
    "# App title and description\n",
    "st.title(\" Deployed Streamlit Application\")\n",
    "st.write(\"This app is hosted via GitHub and Streamlit Community Cloud.\")\n",
    "\n",
    "# Sidebar inputs\n",
    "st.sidebar.header(\"User Controls\")\n",
    "num_points = st.sidebar.slider(\"Number of data points\", min_value=10, max_value=100, value=50)\n",
    "chart_type = st.sidebar.selectbox(\"Select Chart Type\", [\"Line Chart\", \"Bar Chart\"])\n",
    "\n",
    "# Generate sample data\n",
    "data = pd.DataFrame({\n",
    "    \"Step\": np.arange(1, num_points + 1),\n",
    "    \"Value\": np.random.randn(num_points).cumsum()\n",
    "})\n",
    "\n",
    "# Display data and chart\n",
    "st.subheader(\"Interactive Visualization\")\n",
    "if chart_type == \"Line Chart\":\n",
    "    st.line_chart(data.set_index(\"Step\"))\n",
    "else:\n",
    "    st.bar_chart(data.set_index(\"Step\"))\n",
    "\n",
    "if st.checkbox(\"Show Raw Data\"):\n",
    "    st.dataframe(data)"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 7,
   "id": "77064620-3d17-4d3b-868e-e0f102c93185",
   "metadata": {},
   "outputs": [
    {
     "data": {
      "text/plain": [
       "array([ 0.99044836,  1.57475446,  1.50036723,  0.08128127, -1.35005383,\n",
       "       -1.53322121, -2.39487802, -0.43152812, -0.59726674, -0.60695835])"
      ]
     },
     "execution_count": 7,
     "metadata": {},
     "output_type": "execute_result"
    }
   ],
   "source": [
    "np.random.randn(1,10).cumsum()"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "c82be4e7-195e-4e78-ab65-2374291cb792",
   "metadata": {},
   "outputs": [],
   "source": []
  }
 ],
 "metadata": {
  "kernelspec": {
   "display_name": "Python [conda env:base] *",
   "language": "python",
   "name": "conda-base-py"
  },
  "language_info": {
   "codemirror_mode": {
    "name": "ipython",
    "version": 3
   },
   "file_extension": ".py",
   "mimetype": "text/x-python",
   "name": "python",
   "nbconvert_exporter": "python",
   "pygments_lexer": "ipython3",
   "version": "3.13.5"
  }
 },
 "nbformat": 4,
 "nbformat_minor": 5
}

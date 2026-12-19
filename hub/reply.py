"""Short, bounded owner messages. Never echo untrusted fields or infer identity."""
from time import perf_counter

TEXT = {
    'visitor':'Possible visitor detected.',
    'ring':'A visitor requested a ring.',
    'message':'A visitor requested the message option.',
    'cancel':'The last request was cancelled.',
    'urgent':'Urgent gesture detected. Check the door if safe.',
    'dnd_on':'Do not disturb is on. Urgent alerts still pass.',
    'dnd_off':'Do not disturb is off.',
    'held_ring':'Ring logged quietly during do not disturb.',
    'held_message':'Message request logged quietly during do not disturb.'
}

def make_reply(action, cause, days_left, visitors, key=None):
    start=perf_counter()
    label='held_'+action if key=='held' else key or action
    estimate='Battery estimate unavailable.' if days_left is None else f'Battery about {days_left:.1f} days.'
    message=f'{TEXT[label]} {estimate}'
    return message, 'local template', round((perf_counter()-start)*1000,6)

# 004 · Can AI invent a better way to think about something?

[Reshape](../../reshape.md) · [Apply](../../apply.md) · [Challenge](../../challenge.md) · [Experiment](try.md) · [Connect](../../connect.md)

[Read the interactive edition](https://ramparte.github.io/executable-notebook/004/) · [Try the three traffic lights](https://ramparte.github.io/executable-notebook/004/demo.html)

Suppose you ride your bike to work and there are three traffic lights on the way. You’re sitting at home figuring out when you’d reach each light if you could pedal along at a steady pace the whole way. Pick any two of the lights, even the first and the last, and you can find a time to leave that puts you at both of them on green.

Does that mean there’s a time you can leave and catch all three?

There’s a fairly easy way to draw this problem that will let you answer that question. There’s a slightly different way to draw it that will let you answer a bunch of other questions, including a fairly surprising one about what would happen if the city gave you one more second of green at any one of the lights.

Sam’s been wondering about something you could do with AI, given how good it’s getting at making pictures, writing code and doing math. Can you get it to invent new ways of representing things that let us reason about problems we couldn’t get our heads around before?

You live a block from the first light, and the lights are a block apart. It takes you 20 seconds to ride a block. Each light is green for 40 seconds and red for 20, repeating every minute. We’ll dispense with yellow lights, hills, cars, the time it takes you to get up to speed, etc. You want to ride at a steady pace all the way through.

Now, the first light turns green 20 seconds after the minute. You’re 20 seconds away from it. So as far as you’re concerned, sitting on your bike in front of your house, it turns green *on the minute*. That’s when you can leave.

What would happen if we set all three clocks that way?

Hit [**Slide the clocks**](https://ramparte.github.io/executable-notebook/004/demo.html). We’ll slide the first strip of lights 20 seconds to the left, the second 40 seconds and the third a full minute. Since the whole thing repeats every minute, we can throw away the extra copies.

![After shifting each row by the ride time to that light, the red bands cover seconds 40 to 60, 0 to 20 and 20 to 40 respectively. Every departure runs into exactly one red.](../../docs/004/fig3.png)

Now pick a time to leave and look straight down. Each light is telling you what color it’ll be when you get there if you keep pedaling.

Well, crap. The city has managed to arrange things so that no matter when you leave the house, exactly one of the three lights will be red when you’d get there. You can even pick which one. So you can catch any two you like, but you can’t catch all three.

There’s something else you can see now. There are three little red strips, each 20 seconds long, and they have to cover a whole minute to keep you from getting through. There’s exactly enough red to do it. If any two strips overlap even a little, there has to be a hole somewhere else!

So if somebody at the city screws up this exquisitely bad arrangement by moving one of the clocks a couple of seconds in either direction, you’ll be able to get through. And if they shorten any one of the reds by a second, *there’s no longer any way they can set the clocks that will stop you every time*. Even if they know how fast you ride and are out to get you personally.

How much of this did the AI invent? Well, I came up with this particular puzzle and the idea of sliding the clocks in the course of working on this post. I’d be pretty surprised if I were the first to think of either. People have been working on traffic lights for a long time, and changing the frame of reference to make a moving object sit still is a very old trick.

What interests me is how the question changed. We started out looking for a time to leave the house. Once we could pick up the red pieces and move them around, we could say something about *every possible way of setting the clocks*. We didn’t have to try any of them. And you can probably work out for yourself how much trouble we’d be in if they put in a fourth light.

One of the tests I’d try is to give it a problem I’d already solved the hard way, get a bunch of different ways of drawing it, and then go get a second problem I hadn’t shown it. Is there anything I can do with one of those drawings that makes the second problem easy? Did I notice something I hadn’t even thought to ask about?

I have no idea if an AI can come up with the next Feynman diagrams. I do wonder how many people have a problem that would yield to a much smaller invention, about the size of sliding three clocks sideways, and have never had anybody handy to sit around drawing funny pictures with them all afternoon.

[Read the essay on Substack](https://executablenotebook.substack.com/p/can-ai-invent-a-better-way-to-think) · [Browse the notebook](../../INDEX.md)

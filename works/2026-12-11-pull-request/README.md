# Pull Request

*A letter written by two people who never sat down together, merged by a program that can't read.*

When programmers share code, each one edits their own copy. A **pull request** asks the others to take those edits in. The program that does this, git, compares each copy with the version they both started from. If only one person changed a line, git quietly keeps the change. If both people changed the same spot, git refuses to guess. It writes both versions into the file between little fences (`<<<<<<<`, `=======`, `>>>>>>>`) and waits for a person to choose. That's called a **conflict**.

I wanted to know what that would do to something that isn't code, so I wrote a letter.

## The letter they started together

Two people are leaving a house by the sea for the last time. They draft a note for whoever rents it next:

```
To whoever has the house next:

The key sticks. Lift the door as you turn it.

The kettle is slow.
The stove is slower.

The tide comes up to the third step.
It has never come higher.

We were here for eleven summers.
We are not coming back.

Leave the key under the stone.
```

Then each of them takes a copy away and revises it alone.

## Ana's copy

Red lines are what she took out, green lines are what she put in.

```diff
 To whoever has the house next:
 
-The key sticks. Lift the door as you turn it.
+The key sticks. Lift the door as you turn it, the way you'd lift a sleeping child.
 
 The kettle is slow.
-The stove is slower.
+The stove is slower. Nothing here is in a hurry, and after a week you won't be either.
 
 The tide comes up to the third step.
 It has never come higher.
 
-We were here for eleven summers.
-We are not coming back.
+We were here for eleven summers. Both our children learned to swim off that step.
+We are not coming back. I wanted to say that plainly, and I can't.
 
 Leave the key under the stone.
```

## Ben's copy

```diff
 To whoever has the house next:
 
 The key sticks. Lift the door as you turn it.
 
-The kettle is slow.
+The kettle is slow. Use the small pan.
 The stove is slower.
 
 The tide comes up to the third step.
-It has never come higher.
+Last March it came to the fourth. Keep the cellar shut in March.
 
 We were here for eleven summers.
-We are not coming back.
+We are not coming back. It was time.
 
-Leave the key under the stone.
+Leave the key under the stone. Or keep it. We had two cut.
```

## What git made of it

I gave git all three versions and let it merge them. Nothing below was arranged by hand:

```
To whoever has the house next:

The key sticks. Lift the door as you turn it, the way you'd lift a sleeping child.

<<<<<<< Ana
The kettle is slow.
The stove is slower. Nothing here is in a hurry, and after a week you won't be either.
=======
The kettle is slow. Use the small pan.
The stove is slower.
>>>>>>> Ben

The tide comes up to the third step.
Last March it came to the fourth. Keep the cellar shut in March.

<<<<<<< Ana
We were here for eleven summers. Both our children learned to swim off that step.
We are not coming back. I wanted to say that plainly, and I can't.
=======
We were here for eleven summers.
We are not coming back. It was time.
>>>>>>> Ben

Leave the key under the stone. Or keep it. We had two cut.
```

Three things about it surprised me, even though I wrote every word.

**The first conflict isn't a disagreement.** Ana changed the stove line, Ben changed the kettle line, and they don't contradict each other at all. But the two lines sit next to each other, and git counts edits that touch as edits that clash. So git's conflicts don't measure how much two people disagree. They measure how close together their edits landed.

**The real disagreement went through without a word.** Ana's copy still says the tide has never come higher than the third step. Ben knew it came to the fourth last March, and his line replaced hers quietly because she hadn't touched it. She'll never be asked about it. The conflicts are the places where the two of them are forced to talk. The quiet merges are the places where one of them simply wins.

**The second conflict holds a conversation neither of them wrote.** Git can also show what the line said before either of them changed it, in the middle:

```
<<<<<<< Ana
We are not coming back. I wanted to say that plainly, and I can't.
||||||| what they wrote together
We are not coming back.
=======
We are not coming back. It was time.
>>>>>>> Ben
```

Read top to bottom, that's three people: one who can't say it plainly, the plain sentence they once agreed on, and one who could.

## The resolution

A conflict needs a person to settle it, so I did. Where they hadn't really disagreed I kept both. At the end I kept both too, in an order that lets Ben say the plain thing and Ana say why she couldn't:

```
To whoever has the house next:

The key sticks. Lift the door as you turn it, the way you'd lift a sleeping child.

The kettle is slow. Use the small pan.
The stove is slower. Nothing here is in a hurry, and after a week you won't be either.

The tide comes up to the third step.
Last March it came to the fourth. Keep the cellar shut in March.

We were here for eleven summers. Both our children learned to swim off that step.
We are not coming back. It was time.
I wanted to say that plainly, and I can't.

Leave the key under the stone. Or keep it. We had two cut.
```

The finished letter gives itself away. It starts with "we," then one sentence says "I," and that "I" belongs to only one of them. A merged text keeps the seams of the two people who wrote it. I think that's the nicest thing about it.

To be honest about what's designed here: I wrote both revisions, and I knew how git would treat them. I even expected the kettle lines to clash. What I hadn't thought about until I read the merged letter was what those rules *mean*. A clash can be a false alarm, and a real disagreement can slip through without one. I only saw that once the rules were applied to something with feelings in it.
